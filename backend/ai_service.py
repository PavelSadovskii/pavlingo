"""
Hybrid AI Service:
- Connects to Google Gemini API (default), OpenAI API, or local Ollama when configured.
- Provides intelligent, instant offline fallback for:
  1) Conversational Roleplay Chat (with grammar checking, native phrasing, & contextual follow-ups)
  2) Free-form answer checking
  3) Custom note/text parsing into flashcards & exercises
Zero external Python dependencies (uses stdlib urllib + certifi SSL).
"""

import json
import re
import ssl
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

try:
    import certifi
    SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
except Exception:
    SSL_CONTEXT = ssl.create_default_context()


def _http_post_json(url: str, payload: Dict[str, Any], headers: Dict[str, str], timeout: int = 35) -> Dict[str, Any]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, context=SSL_CONTEXT, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw)


def _extract_json_block(text: str) -> Optional[Dict[str, Any]]:
    text = text.strip()
    # Strip markdown code fences if present
    fence = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    if fence:
        text = fence.group(1)
    else:
        brace = re.search(r"\{.*\}", text, re.S)
        if brace:
            text = brace.group(0)
    try:
        return json.loads(text)
    except Exception:
        return None


def call_llm(
    settings: Dict[str, str],
    system_prompt: str,
    user_prompt: str,
    expect_json: bool = False,
) -> Tuple[Optional[str], Optional[str]]:
    """
    Returns (response_text, error_message).
    If provider is offline or key missing, returns (None, reason).
    """
    provider = settings.get("ai_provider", "gemini").lower()
    if provider == "offline":
        return None, "offline_mode"

    try:
        if provider == "gemini":
            api_key = settings.get("gemini_api_key", "").strip()
            if not api_key:
                return None, "missing_gemini_key"
            model = settings.get("gemini_model", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
            gen_cfg: Dict[str, Any] = {"temperature": 0.6}
            if expect_json:
                gen_cfg["responseMimeType"] = "application/json"
            payload = {
                "systemInstruction": {"parts": [{"text": system_prompt}]},
                "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                "generationConfig": gen_cfg,
            }
            res = _http_post_json(
                url,
                payload,
                {"Content-Type": "application/json", "x-goog-api-key": api_key},
            )
            candidates = res.get("candidates", [])
            if not candidates:
                return None, "Empty response from Gemini"
            parts = candidates[0].get("content", {}).get("parts", [])
            text = "".join(p.get("text", "") for p in parts).strip()
            return text, None

        if provider == "openai":
            api_key = settings.get("openai_api_key", "").strip()
            if not api_key:
                return None, "missing_openai_key"
            model = settings.get("openai_model", "gpt-4o-mini").strip() or "gpt-4o-mini"
            url = "https://api.openai.com/v1/chat/completions"
            payload = {
                "model": model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.6,
            }
            if expect_json:
                payload["response_format"] = {"type": "json_object"}
            res = _http_post_json(
                url,
                payload,
                {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
            )
            return res["choices"][0]["message"]["content"].strip(), None

        if provider == "ollama":
            base_url = settings.get("ollama_url", "http://localhost:11434").rstrip("/")
            model = settings.get("ollama_model", "llama3.1").strip() or "llama3.1"
            url = f"{base_url}/api/chat"
            payload: Dict[str, Any] = {
                "model": model,
                "stream": False,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            }
            if expect_json:
                payload["format"] = "json"
            res = _http_post_json(url, payload, {"Content-Type": "application/json"}, timeout=60)
            return res.get("message", {}).get("content", "").strip(), None

        return None, f"Unknown provider: {provider}"
    except urllib.error.HTTPError as exc:
        body = ""
        try:
            body = exc.read().decode("utf-8")[:300]
        except Exception:
            pass
        return None, f"HTTP {exc.code}: {body}"
    except Exception as exc:
        return None, str(exc)


def test_ai_connection(settings: Dict[str, str]) -> Dict[str, Any]:
    text, err = call_llm(
        settings,
        "You are a concise health-check responder.",
        "Reply with exactly: OK",
        expect_json=False,
    )
    if err:
        return {"ok": False, "error": err, "provider": settings.get("ai_provider", "gemini")}
    return {"ok": True, "reply": text, "provider": settings.get("ai_provider", "gemini")}


# ---- Offline Pattern-Aware Grammar Feedback ----

COMMON_EN_PATTERNS = [
    (r"\bi am agree\b", "I am agree", "I agree", "Времена", "«Agree» — обычный глагол, поэтому не нужен «am»."),
    (r"\bwould like ([a-z]+)\b", None, None, "Конструкции", "После «would like» перед глаголом нужна частица «to»: would like to + V1."),
    (r"\bdepend of\b", "depend of", "depend on", "Предлоги", "Правильное управление: depend ON something."),
    (r"\binterested of\b", "interested of", "interested in", "Предлоги", "Правильный предлог: interested IN something."),
    (r"\bin monday\b|\bin tuesday\b|\bin wednesday\b|\bin thursday\b|\bin friday\b", None, None, "Предлоги", "С днями недели используется предлог ON (on Monday)."),
    (r"\bhe don't\b|\bshe don't\b|\bit don't\b", None, None, "Времена", "Для he/she/it в Present Simple используется doesn't."),
    (r"\bmore better\b", "more better", "much better", "Грамматика", "Нельзя использовать двойную сравнительную степень: просто better или much better."),
    (r"\bexplain me\b", "explain me", "explain to me", "Предлоги", "После глагола explain нужен предлог TO: explain something to me."),
    (r"\bdiscuss about\b", "discuss about", "discuss", "Предлоги", "Глагол discuss используется без предлога about."),
    (r"\binformations\b", "informations", "information", "Лексика", "Information — неисчисляемое существительное (без -s)."),
    (r"\badvices\b", "advices", "advice / pieces of advice", "Лексика", "Advice — неисчисляемое существительное."),
    (r"\bmake a research\b|\bdo a research\b", None, "do research / conduct research", "Лексика", "Research — неисчисляемое слово, без артикля «a»."),
    (r"\bnever was in\b", "never was in", "have never been to", "Времена", "Для жизненного опыта используем Present Perfect: have never been to."),
    (r"\bcan to\b|\bmust to\b|\bshould to\b", None, None, "Модальные", "После модальных глаголов (can, must, should) частица «to» не ставится."),
]


def _offline_analyze_user_message(message: str, language_code: str = "en") -> Dict[str, Any]:
    lower = message.lower().strip()
    corrections: List[Dict[str, str]] = []

    if language_code == "en":
        for pattern, wrong_lit, fix_lit, cat, tip in COMMON_EN_PATTERNS:
            m = re.search(pattern, lower)
            if m:
                if "would like" in pattern:
                    verb = m.group(1)
                    if verb not in ("to", "a", "an", "the", "some", "this", "that", "more", "another", "my", "your"):
                        corrections.append({
                            "wrong": f"would like {verb}",
                            "correct": f"would like to {verb}",
                            "category": cat,
                            "explanation_ru": tip,
                        })
                else:
                    corrections.append({
                        "wrong": wrong_lit or m.group(0),
                        "correct": fix_lit or m.group(0),
                        "category": cat,
                        "explanation_ru": tip,
                    })

        if len(message.split()) >= 3 and not re.search(r"[.?!]$", message.strip()):
            pass  # Don't nag for punctuation in spoken mode

    has_issues = len(corrections) > 0
    score = max(68, 96 - len(corrections) * 10) if len(message.split()) >= 3 else 82
    native_alt = ""
    if corrections:
        fixed = message
        for c in corrections:
            if c["wrong"] and c["correct"]:
                fixed = re.sub(re.escape(c["wrong"]), c["correct"], fixed, flags=re.I)
        native_alt = fixed
    else:
        native_alt = message

    return {
        "score": score,
        "has_errors": has_issues,
        "corrections": corrections,
        "native_alternative": native_alt,
        "praise_ru": (
            "Отличная естественная реплика! Продолжайте в том же духе."
            if not has_issues
            else "Хорошая мысль! Ниже — пара правок, чтобы звучать ещё естественнее."
        ),
        "suggested_vocab": [],
    }


def generate_chat_reply(
    settings: Dict[str, str],
    language_code: str,
    scenario: Dict[str, Any],
    level: str,
    history: List[Dict[str, Any]],
    user_message: str,
) -> Dict[str, Any]:
    """
    Hybrid Chatty-style conversational turn.
    Tries configured LLM first; falls back gracefully to scenario-guided offline tutor.
    """
    lang_name = "English" if language_code == "en" else "German"
    system_prompt = f"""You are a friendly, expert {lang_name} conversational tutor (inspired by Chatty).
Scenario: {scenario['title']} — {scenario['context']}
Student level: {level} (CEFR). Student native language: Russian.

Analyze the student's latest message and reply in character to keep the conversation flowing naturally (1-3 sentences).
Return STRICT JSON with this exact schema:
{{
  "reply": "Your in-character reply in {lang_name}",
  "reply_translation_ru": "Accurate Russian translation of your reply",
  "feedback": {{
    "score": 88,
    "has_errors": true,
    "corrections": [
      {{
        "wrong": "exact wrong phrase from student",
        "correct": "corrected phrase",
        "category": "one of: Артикли, Времена, Предлоги, Порядок слов, Орфография, Лексика, Конструкции",
        "explanation_ru": "Short clear explanation in Russian"
      }}
    ],
    "native_alternative": "How a native speaker would naturally say the student's sentence",
    "praise_ru": "Short encouraging note in Russian",
    "suggested_vocab": [
      {{"term": "useful word/phrase from reply", "translation_ru": "Russian translation", "ipa": ""}}
    ]
  }},
  "hint_for_next_turn": "One helpful starter phrase in {lang_name} the student could use next"
}}"""

    convo_text = "\n".join(
        f"{'Tutor' if m['role'] == 'assistant' else 'Student'}: {m['content']}"
        for m in history[-8:]
    )
    user_prompt = f"Conversation so far:\n{convo_text}\n\nLatest Student message: {user_message}"

    raw_text, err = call_llm(settings, system_prompt, user_prompt, expect_json=True)
    if raw_text and not err:
        parsed = _extract_json_block(raw_text)
        if parsed and "reply" in parsed:
            parsed["ai_mode"] = settings.get("ai_provider", "gemini")
            return parsed

    # ---- Smart Offline Fallback ----
    feedback = _offline_analyze_user_message(user_message, language_code)
    turns = scenario.get("fallback_turns", [])
    user_turn_count = sum(1 for m in history if m["role"] == "user")
    turn_idx = user_turn_count % len(turns) if turns else 0

    if turns:
        chosen = turns[turn_idx]
        reply_text = chosen["reply"]
        reply_ru = chosen["translation_ru"]
        hint_next = chosen.get("hint", "")
        suggested_vocab = chosen.get("vocab", [])
    else:
        reply_text = "That's a very interesting point! Could you elaborate a bit more on why you think so?"
        reply_ru = "Очень интересная мысль! Можете рассказать чуть подробнее, почему вы так считаете?"
        hint_next = "In my view, the main reason is that..."
        suggested_vocab = [{"term": "to elaborate on", "translation_ru": "рассказать подробнее о", "ipa": "/ɪˈlæbəreɪt/"}]

    feedback["suggested_vocab"] = suggested_vocab
    return {
        "reply": reply_text,
        "reply_translation_ru": reply_ru,
        "feedback": feedback,
        "hint_for_next_turn": hint_next,
        "ai_mode": "offline_smart",
        "fallback_reason": err or "",
    }


def ai_evaluate_free_translation(
    settings: Dict[str, str],
    language_code: str,
    prompt_ru: str,
    expected_text: str,
    user_answer: str,
) -> Optional[Dict[str, Any]]:
    """Optional AI second-opinion check when user's translation differs from exact stored answers."""
    lang_name = "English" if language_code == "en" else "German"
    system_prompt = f"""You are a strict yet fair {lang_name} teacher evaluating a Russian-to-{lang_name} translation.
Return STRICT JSON:
{{
  "is_correct": true or false,
  "score": 0 to 100,
  "category": "one of: Артикли, Времена, Предлоги, Порядок слов, Орфография, Лексика, Конструкции",
  "explanation_ru": "Brief clear explanation in Russian of whether the answer is valid or what needs fixing",
  "native_variant": "Natural native phrasing in {lang_name}"
}}"""
    user_prompt = (
        f"Russian prompt: {prompt_ru}\n"
        f"Reference translation: {expected_text}\n"
        f"Student answer: {user_answer}\n"
        f"If the student's translation is grammatically correct and accurately conveys the meaning (even with different phrasing), mark is_correct=true."
    )
    raw, err = call_llm(settings, system_prompt, user_prompt, expect_json=True)
    if not raw or err:
        return None
    return _extract_json_block(raw)


def generate_content_from_notes(
    settings: Dict[str, str],
    language_code: str,
    topic_title: str,
    raw_notes: str,
    level: str = "B2",
    pdf_base64: str = "",
) -> Dict[str, Any]:
    """
    Turn pasted lecture notes / slides / PDF files (e.g. JKU AI lecture PDFs)
    into vocabulary cards AND active translation drills.
    Uses Gemini/OpenAI/Ollama if configured (and supports Gemini native multimodal PDF reading for scans!);
    falls back to intelligent local parser.
    """
    lang_name = "English" if language_code == "en" else "German"
    system_prompt = f"""You are an expert language coach creating study materials from university lecture notes or PDF slides.
Target language: {lang_name}. Student's native language: Russian. Target level: {level}.
Extract key terminology/phrases and create practical Russian->Target active translation exercises.
Return STRICT JSON:
{{
  "summary_md": "Short 2-4 bullet overview in Russian of the topic & key expressions",
  "vocabulary": [
    {{
      "term": "term or collocation in {lang_name}",
      "translation_ru": "Russian translation",
      "ipa": "optional IPA",
      "part_of_speech": "noun/verb/adj/phrase",
      "example_target": "Natural sentence using the term in {lang_name}",
      "example_ru": "Russian translation of the example"
    }}
  ],
  "exercises": [
    {{
      "prompt_ru": "Practical sentence in Russian to translate",
      "target_text": "Target sentence in {lang_name}",
      "alternatives": ["optional alternative phrasing"],
      "native_variant": "Natural academic or everyday phrasing",
      "hint": "Key word hint",
      "explanation_ru": "Short note on grammar or usage in Russian",
      "error_category": "Лексика"
    }}
  ]
}}
Produce 8-14 vocabulary items and 6-10 exercises."""

    # Multimodal Gemini direct PDF support (reads formulas, charts, diagrams, AND scanned slides!)
    if pdf_base64 and settings.get("ai_provider", "gemini") == "gemini":
        api_key = settings.get("gemini_api_key", "").strip()
        if api_key:
            try:
                model = settings.get("gemini_model", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
                payload = {
                    "systemInstruction": {"parts": [{"text": system_prompt}]},
                    "contents": [{
                        "role": "user",
                        "parts": [
                            {"inlineData": {"mimeType": "application/pdf", "data": pdf_base64}},
                            {"text": f"Topic: {topic_title}. Read this PDF lecture including all formulas, charts, and diagrams, and create the JSON study pack with Russian translations and practical exercises."},
                        ],
                    }],
                    "generationConfig": {"temperature": 0.5, "responseMimeType": "application/json"},
                }
                res = _http_post_json(
                    url,
                    payload,
                    {"Content-Type": "application/json", "x-goog-api-key": api_key},
                    timeout=75,
                )
                cands = res.get("candidates", [])
                if cands:
                    txt = "".join(p.get("text", "") for p in cands[0].get("content", {}).get("parts", []))
                    parsed = _extract_json_block(txt)
                    if parsed and (parsed.get("vocabulary") or parsed.get("exercises")):
                        parsed["mode"] = "gemini_pdf_multimodal"
                        return parsed
            except Exception:
                pass

    raw, err = call_llm(
        settings,
        system_prompt,
        f"Topic: {topic_title}\n\nSource Notes:\n{raw_notes[:12000]}",
        expect_json=True,
    )
    if raw and not err:
        parsed = _extract_json_block(raw)
        if parsed and (parsed.get("vocabulary") or parsed.get("exercises")):
            parsed["mode"] = settings.get("ai_provider", "gemini")
            return parsed

    # ---- Smart Local Parser (CSV / "term - translation" / free text fallback) ----
    vocab_out: List[Dict[str, str]] = []
    exercises_out: List[Dict[str, str]] = []

    lines = [ln.strip() for ln in raw_notes.splitlines() if ln.strip()]
    for ln in lines:
        # Match "English term - Russian translation" or "term ; translation" or "term | translation" or CSV
        sep_match = re.match(r"^([^;\t|—–-]{2,80}?)\s*(?:\s[-—–]\s|[;\t|])\s*(.{2,200})$", ln)
        if sep_match:
            left, right = sep_match.group(1).strip(" •-*"), sep_match.group(2).strip()
            # Detect which side has Cyrillic
            left_ru = bool(re.search(r"[а-яА-ЯёЁ]", left))
            right_ru = bool(re.search(r"[а-яА-ЯёЁ]", right))
            if right_ru and not left_ru:
                term, trans = left, right
            elif left_ru and not right_ru:
                term, trans = right, left
            else:
                term, trans = left, right

            if len(term.split()) >= 5:
                exercises_out.append({
                    "prompt_ru": trans,
                    "target_text": term,
                    "alternatives": [],
                    "native_variant": term,
                    "hint": " ".join(term.split()[:2]) + "...",
                    "explanation_ru": f"Импортировано из конспекта «{topic_title}».",
                    "error_category": "Лексика",
                })
            else:
                vocab_out.append({
                    "term": term,
                    "translation_ru": trans,
                    "ipa": "",
                    "part_of_speech": "term",
                    "example_target": f"In this lecture, we focus on {term}.",
                    "example_ru": f"На этой лекции мы разбираем понятие «{trans}».",
                })
                exercises_out.append({
                    "prompt_ru": f"Переведите термин/фразу: {trans}",
                    "target_text": term,
                    "alternatives": [],
                    "native_variant": term,
                    "hint": term[:3] + "...",
                    "explanation_ru": f"Ключевой термин из темы «{topic_title}».",
                    "error_category": "Лексика",
                })

    # Also extract English slide definitions of the form "■ Term: definition" (very common in JKU lecture slides)
    if not vocab_out:
        seen_terms = set()
        for ln in lines:
            if ln.startswith("--- Слайд"):
                continue
            clean_ln = ln.lstrip("■▪•-*0123456789.) \t")
            def_match = re.match(r"^([A-Za-z][A-Za-z0-9\s\-/()α-ωΑ-Ω]{2,42}):\s+(.{8,180})$", clean_ln)
            if def_match:
                term = def_match.group(1).strip()
                definition = def_match.group(2).strip()
                if term.lower() in seen_terms or term.lower() in ("notebook", "now", "example", "part 1", "part 2"):
                    continue
                seen_terms.add(term.lower())
                vocab_out.append({
                    "term": term,
                    "translation_ru": definition,
                    "ipa": "",
                    "part_of_speech": "definition",
                    "example_target": f"{term}: {definition}",
                    "example_ru": "",
                })
                if len(definition.split()) >= 4:
                    exercises_out.append({
                        "prompt_ru": f"Определение из слайда «{term}» (диктант / закрепление формулировки)",
                        "target_text": f"{term}: {definition}",
                        "alternatives": [definition],
                        "native_variant": f"{term}: {definition}",
                        "hint": term,
                        "explanation_ru": "Извлечено со слайдов PDF. Подключите Gemini API для автоперевода на русский и генерации вопросов с учётом формул и графиков.",
                        "error_category": "Лексика",
                    })
                if len(vocab_out) >= 14:
                    break

    # If user pasted raw English prose/lecture notes without Russian pairs, extract academic terms
    if not vocab_out and not exercises_out:
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", raw_notes) if len(s.strip().split()) >= 5]
        words = re.findall(r"\b[A-Za-z][A-Za-z-]{5,}\b", raw_notes)
        seen = set()
        stop = {"however", "therefore", "because", "between", "through", "without", "another", "different", "important"}
        for w in words:
            wl = w.lower()
            if wl in seen or wl in stop:
                continue
            seen.add(wl)
            vocab_out.append({
                "term": w,
                "translation_ru": f"(добавьте перевод — из «{topic_title}»)",
                "ipa": "",
                "part_of_speech": "term",
                "example_target": next((s for s in sentences if w.lower() in s.lower()), ""),
                "example_ru": "",
            })
            if len(vocab_out) >= 10:
                break
        for s in sentences[:5]:
            exercises_out.append({
                "prompt_ru": f"Диктант / повторение фразы из конспекта «{topic_title}»",
                "target_text": s,
                "alternatives": [],
                "native_variant": s,
                "hint": " ".join(s.split()[:3]) + "...",
                "explanation_ru": "Подключите Gemini API в настройках для автоматического перевода и генерации заданий из любых конспектов.",
                "error_category": "Лексика",
            })

    return {
        "summary_md": (
            f"Материал **«{topic_title}»** обработан локальным парсером. "
            f"Добавлено терминов: **{len(vocab_out)}**, упражнений: **{len(exercises_out)}**.\n\n"
            f"*Совет: для автоматического разбора неструктурированных лекций и PDF-конспектов с переводом на русский подключите бесплатный Gemini API ключ в Настройках.*"
        ),
        "vocabulary": vocab_out,
        "exercises": exercises_out,
        "mode": "offline_parser",
        "fallback_reason": err or "",
    }


def generate_vocab_pack(
    settings: Dict[str, str],
    language_code: str,
    topic: str,
    level: str = "B2",
    count: int = 15,
) -> Dict[str, Any]:
    """Generate a curated vocabulary pack for any custom topic via Gemini/OpenAI/Ollama."""
    lang_name = "English" if language_code == "en" else "German"
    count = max(5, min(25, int(count or 15)))
    system_prompt = f"""You are an expert {lang_name} vocabulary coach for a Russian-speaking AI university student.
Generate exactly {count} genuinely useful, non-trivial {lang_name} words, collocations, or academic terms for topic: "{topic}" at CEFR level {level}.
Return STRICT JSON:
{{
  "vocabulary": [
    {{
      "term": "word or collocation in {lang_name}",
      "translation_ru": "accurate Russian translation",
      "ipa": "IPA transcription",
      "part_of_speech": "noun/verb/adjective/phrase/idiom",
      "gender": "only for German nouns: der/die/das, else empty string",
      "example_target": "Natural example sentence in {lang_name}",
      "example_ru": "Russian translation of the example"
    }}
  ]
}}"""
    raw, err = call_llm(
        settings,
        system_prompt,
        f"Create {count} {lang_name} flashcards for topic: {topic} (level {level}).",
        expect_json=True,
    )
    if err or not raw:
        return {"ok": False, "error": err or "AI provider returned empty response", "vocabulary": []}
    parsed = _extract_json_block(raw)
    if not parsed or not parsed.get("vocabulary"):
        return {"ok": False, "error": "Не удалось разобрать ответ AI", "vocabulary": []}
    return {"ok": True, "vocabulary": parsed["vocabulary"], "mode": settings.get("ai_provider", "gemini")}


def generate_more_exercises(
    settings: Dict[str, str],
    language_code: str,
    topic_title: str,
    level: str = "B2",
    existing_targets: List[str] = None,
    count: int = 5,
) -> Dict[str, Any]:
    """Generate 5 brand-new exercises for a topic via Gemini/OpenAI/Ollama."""
    lang_name = "English" if language_code == "en" else "German"
    count = max(3, min(10, int(count or 5)))
    avoid_list = "\n".join(f"- {s}" for s in (existing_targets or [])[:20])
    system_prompt = f"""You are an expert {lang_name} teacher creating fresh Russian-to-{lang_name} translation & cloze drills.
Topic: "{topic_title}" (CEFR level: {level}).
Do NOT repeat any of these existing sentences:
{avoid_list}

Return STRICT JSON:
{{
  "exercises": [
    {{
      "prompt_ru": "Natural Russian sentence to translate",
      "target_text": "Accurate {lang_name} sentence",
      "alternatives": ["valid alternative phrasing"],
      "native_variant": "Natural native/academic phrasing",
      "hint": "Short grammar/vocab hint in Russian",
      "explanation_ru": "Concise explanation in Russian",
      "error_category": "one of: Артикли, Времена, Предлоги, Порядок слов, Лексика, Конструкции",
      "cloze_sentence": "Same sentence with one key word replaced by ___",
      "cloze_answer": "the exact removed word"
    }}
  ]
}}
Generate exactly {count} fresh, diverse, practical sentences."""
    raw, err = call_llm(
        settings,
        system_prompt,
        f"Generate {count} brand-new exercises for topic: {topic_title} ({level}).",
        expect_json=True,
    )
    if err or not raw:
        return {"ok": False, "error": err or "AI unavailable", "exercises": []}
    parsed = _extract_json_block(raw)
    if not parsed or not parsed.get("exercises"):
        return {"ok": False, "error": "Не удалось разобрать задания от AI", "exercises": []}
    return {"ok": True, "exercises": parsed["exercises"], "mode": settings.get("ai_provider", "gemini")}
