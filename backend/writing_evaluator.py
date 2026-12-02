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
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", cleaned) if len(s.strip()) > 2]

    min_w = int(task.get("min_words", 80))
    max_w = int(task.get("max_words", 300))
    avg_sent_len = round(word_count / max(1, len(sentences)), 1)
    unique_words = {w.lower() for w in words if len(w) > 2}
    lexical_diversity = round((len(unique_words) / max(1, word_count)) * 100)

    lower = cleaned.lower()
    conn_pool = EN_ACADEMIC_CONNECTORS if language_code == "en" else DE_ACADEMIC_CONNECTORS
    found_connectors = sorted({c for c in conn_pool if re.search(r"\b" + re.escape(c) + r"\b", lower)})
    found_hedging = sorted({h for h in EN_HEDGING_WORDS if re.search(r"\b" + re.escape(h) + r"\b", lower)}) if language_code == "en" else []

    issues: List[Dict[str, str]] = []
    if language_code == "en":
        # Check informal markers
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

    # Rubric calculations (0..100 each)
    # 1. Task & Structure
    if word_count == 0:
        structure_score = 0
    elif word_count < min_w:
        structure_score = max(35, round((word_count / min_w) * 85))
    elif word_count > max_w * 1.25:
        structure_score = 82
    else:
        structure_score = 92
    if word_count >= 140 and len(paragraphs) < 2:
        structure_score = max(55, structure_score - 15)
    elif len(paragraphs) >= 2 and word_count >= 130:
        structure_score = min(100, structure_score + 6)

    # 2. Cohesion & Flow
    cohesion_score = min(100, 58 + len(found_connectors) * 11)
    if avg_sent_len < 9 or avg_sent_len > 34:
        cohesion_score = max(45, cohesion_score - 12)

    # 3. Academic Style & Vocabulary
    informal_count = sum(1 for i in issues if i["category"] == "Академический стиль")
    style_score = 72 + min(16, len(found_hedging) * 6) + (8 if lexical_diversity >= 55 else 0) - informal_count * 9
    style_score = max(35, min(100, style_score))

    # 4. Grammar & Accuracy
    gram_issues = sum(1 for i in issues if i["category"] != "Академический стиль")
    grammar_score = max(40, min(98, 94 - gram_issues * 12))

    overall = round((structure_score + cohesion_score + style_score + grammar_score) / 4)

    strengths: List[str] = []
    next_steps: List[str] = []

    if min_w <= word_count <= max_w * 1.2:
        strengths.append(f"Отличный объём текста: {word_count} слов (цель: {min_w}–{max_w}).")
    elif word_count < min_w:
        next_steps.append(f"Текст коротковат ({word_count} слов). Разверните аргументацию хотя бы до {min_w} слов (добавьте пример или объяснение механизма).")

    if len(found_connectors) >= 2:
        strengths.append(f"Хорошая академическая связность — использованы связки: {', '.join(found_connectors[:6])}.")
    else:
        next_steps.append("Добавьте больше логических связок (например: however, whereas, consequently, furthermore, nevertheless), чтобы предложения плавно вытекали друг из друга.")

    if found_hedging:
        strengths.append(f"Присутствует академическая осторожность (hedging): {', '.join(found_hedging[:4])}.")
    elif language_code == "en":
        next_steps.append("Для научных работ добавляйте hedging (suggests that, tends to, appears to, may), чтобы выводы не звучали слишком категорично.")

    if word_count >= 140 and len(paragraphs) < 2:
        next_steps.append("Разбейте текст на отдельные абзацы (пустой строкой): один абзац — одна главная мысль.")
    if avg_sent_len < 11 and word_count >= 50:
        next_steps.append(f"Средняя длина предложения ({avg_sent_len} слов) коротковата для уровня B2–C1 — объединяйте простые фразы через which / whereas / although.")
    elif avg_sent_len > 32:
        next_steps.append(f"Предложения слишком длинные (в среднем {avg_sent_len} слов) — разбивайте сверхдлинные периоды для читаемости.")

    if not informal_count and word_count >= 50:
        strengths.append("Выдержан формальный академический регистр (без разговорных сокращений и сленга).")
    elif informal_count:
        next_steps.append(f"Найдено {informal_count} элементов разговорного стиля — замените сокращения и неформальные обороты на академические аналоги.")

    return {
        "overall_score": overall,
        "estimated_cefr": "C1" if overall >= 88 else ("B2+" if overall >= 78 else ("B2" if overall >= 65 else "B1+")),
        "rubric": {
            "structure": structure_score,
            "cohesion": cohesion_score,
            "academic_style": style_score,
            "grammar": grammar_score,
        },
        "metrics": {
            "word_count": word_count,
            "sentence_count": len(sentences),
            "paragraph_count": len(paragraphs),
            "avg_sentence_len": avg_sent_len,
            "lexical_diversity": lexical_diversity,
            "connectors_used": found_connectors,
            "hedging_used": found_hedging,
        },
        "strengths_ru": strengths,
        "improvements_ru": next_steps,
        "corrections": issues,
        "upgraded_excerpt": "",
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
    Runs local metrics + optionally upgrades feedback with Gemini/OpenAI/Ollama professor-level C1 review.
    """
    offline = _offline_academic_review(text, task, language_code)
    if offline["metrics"]["word_count"] < 12:
        offline["improvements_ru"].insert(0, "Напишите хотя бы 2–3 полноценных предложения, чтобы получить развёрнутый академический разбор.")
        return offline

    lang_name = "English" if language_code == "en" else "German"
    topic_label = custom_topic.strip() or task.get("title", "Academic Essay")
    system_prompt = f"""You are a supportive yet rigorous university academic writing supervisor (Johannes Kepler University Linz, Artificial Intelligence BSc/MSc level).
The student (native Russian speaker) is gradually training from B2 to C1 to write their Bachelor's Thesis in {lang_name}.

Evaluate their text on topic: "{topic_label}" (target level: {task.get('level', 'B2-C1')}, target words: {task.get('min_words')}-{task.get('max_words')}).
Return STRICT JSON:
{{
  "overall_score": 84,
  "estimated_cefr": "B2+",
  "rubric": {{
    "structure": 85,
    "cohesion": 82,
    "academic_style": 80,
    "grammar": 88
  }},
  "strengths_ru": ["2-3 specific strengths in Russian"],
  "improvements_ru": ["3-4 concrete actionable tips in Russian for reaching C1 / Bachelor Thesis quality"],
  "corrections": [
    {{
      "wrong": "exact phrase from student text",
      "correct": "improved C1 academic phrasing",
      "category": "one of: Артикли, Времена, Предлоги, Порядок слов, Лексика, Конструкции, Академический стиль",
      "explanation_ru": "clear explanation in Russian"
    }}
  ],
  "upgraded_excerpt": "A polished C1 publication-ready rewrite of 2-4 key sentences (or the strongest paragraph) from the student's text in {lang_name}, so they can see how a researcher would write it."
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
