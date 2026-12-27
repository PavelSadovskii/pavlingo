"""
Hybrid Academic Writing Evaluator (B2 -> C1 -> Bachelor Thesis level).
1) Smart Offline Academic Analyzer (always works, instant, zero cost):
   - Word count, paragraph structure, sentence length balance
   - Academic connectors & discourse markers detection
   - Academic hedging detection
   - Informal style & contraction red-flag detector with formal replacements
   - Common grammar error detector (shared with ai_service)
   - Lexical diversity (TTR) + 4-criterion rubric score (0-100)
2) Gemini / OpenAI / Ollama Deep Academic Reviewer (when configured):
   - Professor-grade line-by-line edits, Russian explanations, thesis tips, and a C1 upgraded rewrite!
"""

import re
from typing import Any, Dict, List

from backend import ai_service

EN_ACADEMIC_CONNECTORS = [
    "however", "nevertheless", "nonetheless", "whereas", "although", "even though",
    "despite", "in spite of", "furthermore", "moreover", "in addition", "consequently",
    "therefore", "thus", "hence", "albeit", "provided that", "given that",
    "in terms of", "on the other hand", "on the one hand", "in contrast",
    "conversely", "specifically", "notably", "accordingly", "as a result",
    "in conclusion", "taken together", "meanwhile", "subsequently",
]

DE_ACADEMIC_CONNECTORS = [
    "jedoch", "dennoch", "allerdings", "darüber hinaus", "außerdem",
    "im gegensatz dazu", "folglich", "deshalb", "daher", "obwohl",
    "während", "zusammenfassend", "insbesondere", "schließlich",
]

EN_HEDGING_WORDS = [
    "suggest", "suggests", "indicate", "indicates", "appear", "appears",
    "tend", "tends", "may", "might", "could", "potentially", "arguably",
    "likely", "partially", "relatively", "primarily", "seem", "seems",
    "can be argued", "to some extent", "under certain",
]

INFORMAL_RULES = [
    (r"\b(don't|doesn't|didn't|isn't|aren't|wasn't|weren't|can't|couldn't|won't|wouldn't|haven't|hasn't|it's|that's|there's|they're|we're|i'm)\b",
     "Разговорное сокращение", "В академических текстах и бакалаврской работе используйте полные формы (do not, is not, cannot, it is).", "Академический стиль"),
    (r"\ba lot of\b|\blots of\b",
     "«a lot of / lots of» — слишком разговорно", "Замените на: a substantial number of, numerous, considerable, significant.", "Академический стиль"),
    (r"\bvery good\b|\breally good\b|\bpretty good\b",
     "«very/really good» — слабая разговорная оценка", "Замените на: effective, robust, compelling, superior, promising.", "Академический стиль"),
    (r"\bvery big\b|\breally big\b|\bhuge\b",
     "«very big / huge» — разговорный стиль", "Замените на: substantial, considerable, extensive, large-scale.", "Академический стиль"),
    (r"\bstuff\b|\bthings\b",
     "«stuff / things» — слишком расплывчато для научной работы", "Уточните термин: factors, aspects, components, phenomena, elements.", "Лексика"),
    (r"\bgonna\b|\bwanna\b|\bkinda\b|\bsorta\b",
     "Сленговое сокращение", "В академическом письме недопустимо: используйте going to, want to, somewhat.", "Академический стиль"),
    (r"\bget better\b",
     "«get better» — разговорный глагол", "Замените на: improve, enhance, outperform, achieve higher performance.", "Академический стиль"),
    (r"\bin my opinion\b|\bi think\b",
     "Прямое «I think / In my opinion» звучит субъективно", "В научных работах лучше: It can be argued that..., Evidence suggests that..., We argue that...", "Академический стиль"),
]


def _offline_academic_review(text: str, task: Dict[str, Any], language_code: str = "en") -> Dict[str, Any]:
    cleaned = text.strip()
    words = re.findall(r"[A-Za-zÄÖÜäöüß0-9'-]+", cleaned)
    word_count = len(words)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n+", cleaned) if p.strip()]
    raw_sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", cleaned) if len(s.strip()) > 2]
    sentence_count = len(raw_sentences) if raw_sentences else (1 if word_count >= 3 else 0)

    min_w = int(task.get("min_words", 80))
    max_w = int(task.get("max_words", 300))
    min_sents = int(task.get("min_sentences", 1 if min_w < 50 else 3))
    min_paras = int(task.get("min_paragraphs", 2 if min_w >= 130 else 1))
    tier = int(task.get("tier") or (1 if min_w <= 45 else 2 if min_w <= 65 else 3 if min_w <= 125 else 5))
    register = (task.get("register") or ("academic" if min_w >= 80 and not task.get("tier") else "neutral")).lower()
    is_academic = register == "academic"
    target_phrases = [str(p).strip() for p in (task.get("target_phrases") or []) if str(p).strip()]

    avg_sent_len = round(word_count / max(1, sentence_count), 1)
    unique_words = {w.lower() for w in words if len(w) > 2}
    lexical_diversity = round((len(unique_words) / max(1, word_count)) * 100)

    lower = cleaned.lower()
    conn_pool = EN_ACADEMIC_CONNECTORS if language_code == "en" else DE_ACADEMIC_CONNECTORS
    found_connectors = sorted({c for c in conn_pool if re.search(r"\b" + re.escape(c) + r"\b", lower)})
    found_hedging = sorted({h for h in EN_HEDGING_WORDS if re.search(r"\b" + re.escape(h) + r"\b", lower)}) if language_code == "en" else []
    used_targets = [
        tp for tp in target_phrases
        if re.search(r"(?:^|\W)" + re.escape(tp.lower()) + r"(?:$|\W)", lower)
    ]

    issues: List[Dict[str, str]] = []
    if language_code == "en":
        # Check informal markers ONLY on academic register tasks
        if is_academic:
            for pattern, title, tip, cat in INFORMAL_RULES:
                for m in re.finditer(pattern, cleaned, flags=re.I):
                    issues.append({
                        "wrong": m.group(0),
                        "correct": title,
                        "category": cat,
                        "explanation_ru": tip,
                    })
                    if len(issues) >= 10:
                        break
        # Check common grammar traps from ai_service
        for pattern, wrong_lit, fix_lit, cat, tip in ai_service.COMMON_EN_PATTERNS:
            m = re.search(pattern, lower)
            if m:
                issues.append({
                    "wrong": wrong_lit or m.group(0),
                    "correct": fix_lit or "см. пояснение",
                    "category": cat,
                    "explanation_ru": tip,
                })
        # Basic punctuation / capitalization hint on short sentences
        if word_count >= 5 and cleaned and not re.search(r"[.!?]$", cleaned):
            issues.append({
                "wrong": cleaned[-20:],
                "correct": cleaned[-20:] + ".",
                "category": "Пунктуация",
                "explanation_ru": "Не забывайте завершать предложение точкой, вопросительным или восклицательным знаком.",
            })

    # Rubric calculations (0..100 each)
    # 1. Task & Structure
    if word_count == 0:
        structure_score = 0
    elif word_count < min_w:
        structure_score = max(35, round((word_count / max(1, min_w)) * 85))
    elif word_count > max_w * 1.35:
        structure_score = 84
    else:
        structure_score = 92
    if sentence_count < min_sents:
        structure_score = max(45, structure_score - 12)
    if min_paras >= 2 and len(paragraphs) < min_paras:
        structure_score = max(55, structure_score - 14)
    elif len(paragraphs) >= min_paras and word_count >= min_w:
        structure_score = min(100, structure_score + 6)

    # 2. Cohesion & Target Patterns
    if tier <= 2:
        target_bonus = min(30, len(used_targets) * 12)
        cohesion_score = min(100, 64 + target_bonus + len(found_connectors) * 8)
    else:
        cohesion_score = min(100, 56 + len(found_connectors) * 11 + min(18, len(used_targets) * 6))
        if avg_sent_len < 9 or avg_sent_len > 36:
            cohesion_score = max(45, cohesion_score - 10)

    # 3. Style & Vocabulary
    informal_count = sum(1 for i in issues if i["category"] == "Академический стиль")
    if is_academic:
        style_score = 72 + min(16, len(found_hedging) * 6) + (8 if lexical_diversity >= 55 else 0) + min(10, len(used_targets) * 4) - informal_count * 9
    else:
        style_score = 74 + min(18, len(used_targets) * 6) + (8 if lexical_diversity >= 55 else 0)
    style_score = max(35, min(100, style_score))

    # 4. Grammar & Accuracy
    gram_issues = sum(1 for i in issues if i["category"] != "Академический стиль")
    grammar_score = max(40, min(98, 94 - gram_issues * 11))

    overall = round((structure_score + cohesion_score + style_score + grammar_score) / 4)

    strengths: List[str] = []
    next_steps: List[str] = []

    if min_w <= word_count <= max_w * 1.3:
        strengths.append(f"Отличный объём для этой ступени: {word_count} слов (цель: {min_w}–{max_w}).")
    elif word_count < min_w:
        next_steps.append(f"Текст пока коротковат ({word_count} слов). Допиши ещё хотя бы {min_w - word_count} слов, чтобы достичь цели ступени ({min_w}–{max_w}).")

    if used_targets:
        strengths.append(f"Использованы конструкции главы ({len(used_targets)}/{len(target_phrases)}): {', '.join(used_targets[:5])}.")
    elif target_phrases:
        next_steps.append(f"Попробуй вплести 2–3 опорные фразы из главы: {', '.join(target_phrases[:4])}.")

    if sentence_count < min_sents:
        next_steps.append(f"Постарайся написать минимум {min_sents} законченных предложений (сейчас: {sentence_count}).")

    if min_paras >= 2 and len(paragraphs) < min_paras:
        next_steps.append(f"Раздели текст на {min_paras} отдельные абзаца пустой строкой (Enter × 2): один абзац — одна законченная мысль.")
    elif min_paras >= 2 and len(paragraphs) >= min_paras:
        strengths.append(f"Хорошая разбивка на абзацы ({len(paragraphs)} абз.) — текст удобно читать.")

    if tier >= 3:
        if len(found_connectors) >= 2:
            strengths.append(f"Хорошая связность — использованы связки: {', '.join(found_connectors[:6])}.")
        else:
            next_steps.append("Добавьте больше логических связок (however, whereas, although, consequently, furthermore), чтобы мысли плавно переходили друг в друга.")

    if is_academic:
        if found_hedging:
            strengths.append(f"Присутствует академическая осторожность (hedging): {', '.join(found_hedging[:4])}.")
        elif language_code == "en" and tier >= 4:
            next_steps.append("Для академических текстов C1–C2 добавляйте hedging (suggests that, tends to, appears to, may), чтобы выводы звучали научно.")
        if not informal_count and word_count >= 50:
            strengths.append("Выдержан формальный академический регистр (без разговорных сокращений и сленга).")
        elif informal_count:
            next_steps.append(f"Найдено {informal_count} разговорных оборотов — замените их на более формальные аналоги.")

    if tier >= 3 and avg_sent_len < 10 and word_count >= 50:
        next_steps.append(f"Средняя длина предложения ({avg_sent_len} слов) коротковата — объединяйте простые фразы через which / whereas / although.")
    elif avg_sent_len > 34:
        next_steps.append(f"Предложения слишком длинные (в среднем {avg_sent_len} слов) — разбивайте сверхдлинные периоды для ясности.")

    if not strengths:
        strengths.append("Хороший старт! Продолжайте развивать мысль, опираясь на конструкции главы.")

    target_level_lbl = str(task.get("level") or "B2")
    if tier == 1:
        est_cefr = "A2" if overall >= 84 else "A1+"
    elif tier == 2:
        est_cefr = "B1+" if overall >= 85 else "B1"
    elif tier == 3:
        est_cefr = "B2+" if overall >= 86 else "B2"
    elif tier == 6:
        est_cefr = "C2" if overall >= 90 else ("C1+" if overall >= 80 else "C1")
    else:
        est_cefr = "C1" if overall >= 88 else ("B2+" if overall >= 78 else ("B2" if overall >= 65 else target_level_lbl))

    return {
        "overall_score": overall,
        "estimated_cefr": est_cefr,
        "rubric": {
            "structure": structure_score,
            "cohesion": cohesion_score,
            "academic_style": style_score,
            "grammar": grammar_score,
        },
        "metrics": {
            "word_count": word_count,
            "sentence_count": sentence_count,
            "paragraph_count": len(paragraphs),
            "avg_sentence_len": avg_sent_len,
            "lexical_diversity": lexical_diversity,
            "connectors_used": found_connectors,
            "hedging_used": found_hedging,
            "target_phrases_used": used_targets,
            "target_phrases_total": len(target_phrases),
        },
        "strengths_ru": strengths,
        "improvements_ru": next_steps,
        "corrections": issues,
        "upgraded_excerpt": task.get("model_example", ""),
        "ai_mode": "offline_academic",
    }


def evaluate_academic_writing(
    settings: Dict[str, str],
    language_code: str,
    task: Dict[str, Any],
    text: str,
    custom_topic: str = "",
) -> Dict[str, Any]:
    """
    Runs local metrics + optionally upgrades feedback with Gemini/OpenAI/Ollama review.
    Supports progressive textbook tiers from 1-sentence A1/A2 tasks up to C2 multi-paragraph essays.
    """
    offline = _offline_academic_review(text, task, language_code)
    min_w = int(task.get("min_words", 80))
    llm_min_words = 6 if min_w <= 45 else 12
    if offline["metrics"]["word_count"] < llm_min_words:
        offline["improvements_ru"].insert(0, f"Напишите хотя бы {llm_min_words} слов, чтобы получить подробный разбор.")
        return offline

    lang_name = "English" if language_code == "en" else "German"
    topic_label = custom_topic.strip() or task.get("title", "Writing Practice")
    target_level = task.get("level", "B2-C1")
    register = task.get("register", "academic")
    target_phrases = task.get("target_phrases") or []
    phrases_hint = f"Target chapter vocabulary/patterns to encourage: {', '.join(target_phrases[:8])}." if target_phrases else ""
    register_note = (
        "This is an everyday/conversational level exercise: natural contractions (I'm, don't) are completely fine; focus on natural phrasing and chapter grammar."
        if register == "everyday"
        else "This is an academic/formal writing task: check formal register, cohesion, hedging, and precision."
        if register == "academic"
        else "This is a clear neutral/professional writing task: balance clarity, natural collocations, and grammatical accuracy."
    )

    system_prompt = f"""You are a supportive yet sharp Oxford/JKU {lang_name} writing tutor coaching a Russian-speaking student through a progressive textbook writing ladder (from phrases & single sentences up to C2 multi-paragraph essays).

Evaluate the student's text on topic: "{topic_label}" (target level: {target_level}, target words: {task.get('min_words')}-{task.get('max_words')}, target paragraphs: {task.get('min_paragraphs', 1)}).
{register_note}
{phrases_hint}

Return STRICT JSON:
{{
  "overall_score": 84,
  "estimated_cefr": "{target_level}",
  "rubric": {{
    "structure": 85,
    "cohesion": 82,
    "academic_style": 80,
    "grammar": 88
  }},
  "strengths_ru": ["2-3 specific strengths in Russian"],
  "improvements_ru": ["2-4 concrete actionable tips in Russian tailored to {target_level}"],
  "corrections": [
    {{
      "wrong": "exact phrase from student text",
      "correct": "improved natural phrasing",
      "category": "one of: Артикли, Времена, Предлоги, Порядок слов, Лексика, Конструкции, Стиль",
      "explanation_ru": "clear explanation in Russian"
    }}
  ],
  "upgraded_excerpt": "A polished, natural {target_level}-level rewrite of the student's text (or key paragraph) in {lang_name} so they can see how a native speaker / strong writer would express their exact idea."
}}"""

    raw, err = ai_service.call_llm(
        settings,
        system_prompt,
        f"Student text ({offline['metrics']['word_count']} words):\n\n{text[:7000]}",
        expect_json=True,
    )
    if raw and not err:
        parsed = ai_service._extract_json_block(raw)
        if parsed and "overall_score" in parsed:
            parsed["metrics"] = offline["metrics"]
            parsed["ai_mode"] = settings.get("ai_provider", "gemini")
            return parsed

    offline["fallback_reason"] = err or ""
    return offline
