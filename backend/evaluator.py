"""
Smart Answer Evaluator for Writing, Translation, Dictation, and Speaking Drills.
Features:
- Normalization of contractions (I'm <-> I am, don't <-> do not, etc.)
- British / American spelling tolerance (colour/color, optimise/optimize)
- Multi-alternative matching (picks the closest valid answer)
- Word-level Smart Diff (correct / missing / wrong / extra tokens)
- Typo detection via Levenshtein edit distance
- Automatic grammatical error categorization (Articles, Prepositions, Tenses, Word Order, Spelling, etc.)
"""

import difflib
import re
from typing import Any, Dict, List, Tuple

EN_CONTRACTIONS = {
    "i'm": "i am",
    "you're": "you are",
    "he's": "he is",
    "she's": "she is",
    "it's": "it is",
    "we're": "we are",
    "they're": "they are",
    "i've": "i have",
    "you've": "you have",
    "we've": "we have",
    "they've": "they have",
    "i'll": "i will",
    "you'll": "you will",
    "he'll": "he will",
    "she'll": "she will",
    "we'll": "we will",
    "they'll": "they will",
    "i'd": "i would",
    "you'd": "you would",
    "he'd": "he would",
    "she'd": "she would",
    "we'd": "we would",
    "they'd": "they would",
    "don't": "do not",
    "doesn't": "does not",
    "didn't": "did not",
    "isn't": "is not",
    "aren't": "are not",
    "wasn't": "was not",
    "weren't": "were not",
    "haven't": "have not",
    "hasn't": "has not",
    "hadn't": "had not",
    "won't": "will not",
    "wouldn't": "would not",
    "can't": "cannot",
    "couldn't": "could not",
    "shouldn't": "should not",
    "mustn't": "must not",
    "let's": "let us",
    "there's": "there is",
    "that's": "that is",
    "what's": "what is",
}

UK_US_MAP = {
    "colour": "color",
    "favour": "favor",
    "behaviour": "behavior",
    "neighbour": "neighbor",
    "organise": "organize",
    "optimise": "optimize",
    "analyse": "analyze",
    "generalise": "generalize",
    "regularise": "regularize",
    "minimise": "minimize",
    "maximise": "maximize",
    "centre": "center",
    "programme": "program",
    "modelling": "modeling",
    "labelled": "labeled",
    "travelling": "traveling",
}

ARTICLES = {"a", "an", "the", "der", "die", "das", "ein", "eine", "einen", "einem", "einer"}
PREPOSITIONS = {
    "in", "on", "at", "to", "for", "with", "of", "by", "from", "about", "into", "over", "after",
    "under", "between", "through", "during", "without", "against", "upon", "within",
    "mit", "zu", "auf", "aus", "bei", "nach", "von", "vor", "über", "unter",
}
AUXILIARIES = {
    "am", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "shall", "should",
    "can", "could", "may", "might", "must",
    "bin", "bist", "ist", "sind", "habe", "hast", "hat", "haben", "werde", "wird",
}


def normalize_text(text: str, language_code: str = "en") -> List[str]:
    s = text.strip().lower()
    s = s.replace("’", "'").replace("`", "'").replace("—", " ").replace("-", " ")
    # Keep letters (including German umlauts & ß), digits, apostrophes, and spaces
    s = re.sub(r"[^a-zäöüß0-9'\s]", " ", s)
    tokens = s.split()

    expanded: List[str] = []
    for tok in tokens:
        if language_code == "en":
            if tok in EN_CONTRACTIONS:
                expanded.extend(EN_CONTRACTIONS[tok].split())
                continue
            if tok in UK_US_MAP:
                expanded.append(UK_US_MAP[tok])
                continue
        expanded.append(tok)
    return expanded


def levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    if len(a) < len(b):
        a, b = b, a
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        curr = [i]
        for j, cb in enumerate(b, start=1):
            cost = 0 if ca == cb else 1
            curr.append(min(curr[j - 1] + 1, prev[j] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


def compute_word_diff(user_tokens: List[str], target_tokens: List[str]) -> Tuple[List[Dict[str, str]], float]:
    sm = difflib.SequenceMatcher(None, user_tokens, target_tokens)
    diff_ops: List[Dict[str, str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for tok in target_tokens[j1:j2]:
                diff_ops.append({"type": "equal", "text": tok})
        elif tag == "replace":
            u_chunk = " ".join(user_tokens[i1:i2])
            t_chunk = " ".join(target_tokens[j1:j2])
            diff_ops.append({"type": "replace", "user": u_chunk, "expected": t_chunk})
        elif tag == "delete":
            diff_ops.append({"type": "extra", "user": " ".join(user_tokens[i1:i2])})
        elif tag == "insert":
            diff_ops.append({"type": "missing", "expected": " ".join(target_tokens[j1:j2])})
    return diff_ops, round(sm.ratio() * 100, 1)


MODALS = {"must", "mustn't", "should", "shouldn't", "would", "wouldn't", "could", "couldn't", "may", "might", "can", "cannot", "ought"}
FUNCTION_WORDS = (
    ARTICLES
    | PREPOSITIONS
    | MODALS
    | AUXILIARIES
    | {
        "i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us", "them",
        "my", "your", "his", "its", "our", "their", "this", "that", "these", "those",
        "and", "or", "but", "so", "if", "when", "while", "because", "although", "though",
        "whereas", "not", "no", "very", "too", "as", "than", "then", "there", "here",
        "who", "which", "what", "where", "how", "why", "all", "some", "any", "every",
        "each", "more", "most", "much", "many", "few", "little", "other", "another",
    }
)


IRREGULAR_VERB_FAMILIES = [
    {"go", "goes", "went", "gone", "going"},
    {"do", "does", "did", "done", "doing"},
    {"have", "has", "had", "having"},
    {"be", "am", "is", "are", "was", "were", "been", "being"},
    {"make", "makes", "made", "making"},
    {"take", "takes", "took", "taken", "taking"},
    {"write", "writes", "wrote", "written", "writing"},
    {"see", "sees", "saw", "seen", "seeing"},
    {"run", "runs", "ran", "running"},
    {"come", "comes", "came", "coming"},
    {"get", "gets", "got", "gotten", "getting"},
    {"give", "gives", "gave", "given", "giving"},
    {"find", "finds", "found", "finding"},
    {"think", "thinks", "thought", "thinking"},
    {"know", "knows", "knew", "known", "knowing"},
    {"speak", "speaks", "spoke", "spoken", "speaking"},
    {"say", "says", "said", "saying"},
    {"buy", "buys", "bought", "buying"},
    {"bring", "brings", "brought", "bringing"},
    {"build", "builds", "built", "building"},
    {"send", "sends", "sent", "sending"},
    {"spend", "spends", "spent", "spending"},
    {"keep", "keeps", "kept", "keeping"},
    {"leave", "leaves", "left", "leaving"},
    {"feel", "feels", "felt", "feeling"},
    {"meet", "meets", "met", "meeting"},
    {"lead", "leads", "led", "leading"},
    {"understand", "understands", "understood", "understanding"},
    {"begin", "begins", "began", "begun", "beginning"},
    {"break", "breaks", "broke", "broken", "breaking"},
    {"choose", "chooses", "chose", "chosen", "choosing"},
    {"drive", "drives", "drove", "driven", "driving"},
    {"eat", "eats", "ate", "eaten", "eating"},
    {"fall", "falls", "fell", "fallen", "falling"},
    {"fly", "flies", "flew", "flown", "flying"},
    {"forget", "forgets", "forgot", "forgotten", "forgetting"},
    {"grow", "grows", "grew", "grown", "growing"},
    {"hear", "hears", "heard", "hearing"},
    {"hold", "holds", "held", "holding"},
    {"lose", "loses", "lost", "losing"},
    {"pay", "pays", "paid", "paying"},
    {"rise", "rises", "rose", "risen", "rising"},
    {"sell", "sells", "sold", "selling"},
    {"show", "shows", "showed", "shown", "showing"},
    {"sit", "sits", "sat", "sitting"},
    {"sleep", "sleeps", "slept", "sleeping"},
    {"stand", "stands", "stood", "standing"},
    {"teach", "teaches", "taught", "teaching"},
    {"tell", "tells", "told", "telling"},
    {"wear", "wears", "wore", "worn", "wearing"},
    {"win", "wins", "won", "winning"},
]


def is_inflection_mismatch(u_word: str, e_word: str) -> bool:
    """Detect English grammatical ending/form mismatches (-s/-es/-ies/-ed/-ing & irregular verbs), NOT vocabulary errors."""
    a, b = u_word.lower(), e_word.lower()
    if a == b or len(a) < 2 or len(b) < 2:
        return False
    for fam in IRREGULAR_VERB_FAMILIES:
        if a in fam and b in fam:
            return True
    if len(a) < 3 or len(b) < 3:
        return False
    short, long_ = (a, b) if len(a) < len(b) else (b, a)
    # Direct suffix: work -> works, start -> started, read -> reading, fix -> fixes
    if long_.startswith(short) and long_[len(short):] in ("s", "es", "ed", "d", "ing", "er", "est"):
        return True
    # Drop silent -e: make -> making, stabilize -> stabilized
    if short.endswith("e") and long_.startswith(short[:-1]) and long_[len(short) - 1:] in ("ed", "ing", "es"):
        return True
    # -y -> -ies / -ied: study -> studies / studied
    if short.endswith("y") and long_.startswith(short[:-1]) and long_[len(short) - 1:] in ("ies", "ied"):
        return True
    # Different inflection of same stem (e.g. worked vs working, tests vs testing)
    for suf_a in ("ing", "ed", "es", "s"):
        if a.endswith(suf_a) and len(a) - len(suf_a) >= 3:
            stem = a[:-len(suf_a)]
            for suf_b in ("ing", "ed", "es", "s", ""):
                if b == stem + suf_b or b == stem + "e" + suf_b:
                    return True
    return False


def is_word_order_error(user_tokens: List[str], target_tokens: List[str]) -> bool:
    """Detect exact OR near-exact word order swaps (e.g. 'where is the lab' vs 'where the lab is')."""
    if len(user_tokens) < 3 or len(target_tokens) < 3:
        return False
    if sorted(user_tokens) == sorted(target_tokens):
        return True
    # High token overlap (>= 80%) with displaced positions indicates word order error
    u_set = set(user_tokens)
    t_set = set(target_tokens)
    overlap = len(u_set & t_set)
    if overlap >= max(3, int(len(t_set) * 0.8)) and abs(len(user_tokens) - len(target_tokens)) <= 1:
        # Check if at least two shared tokens appear in inverted relative order
        shared = [w for w in user_tokens if w in t_set]
        t_pos = {w: idx for idx, w in enumerate(target_tokens)}
        inversions = sum(1 for i in range(len(shared) - 1) if t_pos.get(shared[i], 0) > t_pos.get(shared[i + 1], 0))
        if inversions >= 1:
            return True
    return False


def suggest_remediation(
    category: str,
    target_text: str = "",
    topic_id: str = "",
    language_code: str = "en",
    missing_vocab: List[str] = None,
) -> Dict[str, str]:
    """Map an error category + sentence context to the exact Textbook Unit & recommended drill mode."""
    if category == "Лексика":
        words_note = f" ({', '.join(missing_vocab[:3])})" if missing_vocab else ""
        return {
            "category": "Лексика",
            "topic_id": topic_id or ("de_a1_start" if language_code == "de" else "en_a1_foundations"),
            "unit_label": "🃏 Слова главы / Колоды Oxford (Quizlet)",
            "practice_mode": "vocab",
            "tip": f"Здесь дело в подборе слов{words_note}, а не в грамматике. Потренируйте лексику в Quizlet или сохраните слово в словарь!",
        }
    if language_code == "de":
        return {
            "category": category,
            "topic_id": topic_id or "de_a1_start",
            "unit_label": "Unit 1 · Основы немецкого (V2 & артикли)",
            "practice_mode": "builder" if category == "Порядок слов" else "cloze",
            "tip": "Повторите правило V2 и артикли der/die/das в Unit 1.",
        }

    low = (target_text or "").lower()
    if category == "Артикли":
        return {
            "category": category,
            "topic_id": "en_b1_articles_preps",
            "unit_label": "Unit 6 · Артикли и предлоги",
            "practice_mode": "cloze",
            "tip": "Ошибка в артиклях (a / an / the / Ø). Повторите Unit 6 и закрепите на пропусках!",
        }
    if category == "Предлоги":
        return {
            "category": category,
            "topic_id": "en_b1_articles_preps",
            "unit_label": "Unit 6 · Артикли и предлоги",
            "practice_mode": "cloze",
            "tip": "Ошибка в предлоге. Повторите управление глаголов в Unit 6!",
        }
    if category == "Порядок слов":
        if any(k in low for k in ("never have", "rarely ", "seldom ", "not only ", "only after", "only when", "little did", "no sooner", "had we ", "should you ", "were i ")):
            return {
                "category": category,
                "topic_id": "en_c1_inversion",
                "unit_label": "Unit 14 · Inversion (Инверсия)",
                "practice_mode": "builder",
                "tip": "Порядок слов при инверсии (вспомогательный глагол перед подлежащим). Отработайте в Unit 14!",
            }
        if any(k in low for k in ("could you tell me", "do you know", "asked me whether", "asked me when", "asked me if")):
            return {
                "category": category,
                "topic_id": "en_c1_reported_hedging",
                "unit_label": "Unit 16 · Косвенные вопросы",
                "practice_mode": "builder",
                "tip": "В косвенном вопросе нужен прямой порядок слов (where the lab IS). Повторите Unit 16!",
            }
        return {
            "category": category,
            "topic_id": "en_a1_foundations",
            "unit_label": "Unit 1 · Порядок слов (SVO)",
            "practice_mode": "builder",
            "tip": "Сбой порядка слов. Отработайте архитектуру SVO в режиме «Сборка фразы» (Unit 1)!",
        }
    if category == "Окончания и формы":
        if any(k in low for k in ("suggest", "avoid", "worth", "stop", "used to", "look forward", "end up", "put off")):
            return {
                "category": category,
                "topic_id": "en_b2_gerund_infinitive",
                "unit_label": "Unit 9 · Gerund (V-ing) vs Infinitive",
                "practice_mode": "cloze",
                "tip": "Ошибка в форме глагола (-ing / to V1). Повторите Unit 9!",
            }
        return {
            "category": category,
            "topic_id": "en_a1_foundations",
            "unit_label": "Unit 1 · Окончания и Present Simple",
            "practice_mode": "cloze",
            "tip": "Ошибка в окончании (-s / -es / -ed / -ing). Повторите правила окончаний в Unit 1!",
        }
    if category == "Модальные":
        return {
            "category": category,
            "topic_id": "en_b1_modals",
            "unit_label": "Unit 5 · Модальные глаголы",
            "practice_mode": "cloze",
            "tip": "Ошибка в модальном глаголе (must/have to/should/would). Повторите Unit 5!",
        }
    if category == "Времена":
        if "if " in low or "unless " in low or "would have" in low:
            return {
                "category": category,
                "topic_id": "en_b2_conditionals",
                "unit_label": "Unit 11 · Conditionals (0–3 & Mixed)",
                "practice_mode": "cloze",
                "tip": "Ошибка во временах условного предложения. Повторите таблицу Conditionals в Unit 11!",
            }
        if "was " in low or "were " in low or "been " in low or "by the time" in low:
            return {
                "category": category,
                "topic_id": "en_b1_continuous_narrative",
                "unit_label": "Unit 4 · Continuous & Past Perfect",
                "practice_mode": "cloze",
                "tip": "Ошибка в Continuous / Past Perfect. Закрепите в Unit 4!",
            }
        return {
            "category": category,
            "topic_id": "en_b1_perfect_vs_past",
            "unit_label": "Unit 3 · Present Perfect vs Past Simple",
            "practice_mode": "cloze",
            "tip": "Ошибка во времени глагола. Закрепите контраст времён в Unit 3!",
        }
    return {
        "category": category,
        "topic_id": topic_id or "en_b2_connectors",
        "unit_label": "Повторить главу учебника",
        "practice_mode": "cloze",
        "tip": f"Закрепите тему «{category}» в учебнике и серии упражнений.",
    }


def detect_error_category(
    diff_ops: List[Dict[str, str]],
    user_tokens: List[str],
    target_tokens: List[str],
    default_category: str = "Грамматика",
) -> Tuple[str, bool, List[str], List[str]]:
    """Infer error category, whether minor typo, and mismatched content vocabulary lists."""
    changed_user: List[str] = []
    changed_expected: List[str] = []
    only_minor_typos = True
    has_changes = False
    has_inflection_error = False

    for op in diff_ops:
        if op["type"] == "equal":
            continue
        has_changes = True
        if op["type"] == "replace":
            u_words = op["user"].split()
            e_words = op["expected"].split()
            changed_user.extend(u_words)
            changed_expected.extend(e_words)
            if len(u_words) == len(e_words) == 1:
                if is_inflection_mismatch(u_words[0], e_words[0]):
                    has_inflection_error = True
                    only_minor_typos = False
                else:
                    dist = levenshtein(u_words[0], e_words[0])
                    if not (dist <= 1 and len(e_words[0]) >= 4):
                        only_minor_typos = False
            else:
                # Check if any aligned words inside a multi-word replace are inflection errors
                for uw in u_words:
                    if any(is_inflection_mismatch(uw, ew) for ew in e_words):
                        has_inflection_error = True
                only_minor_typos = False
        elif op["type"] == "extra":
            changed_user.extend(op["user"].split())
            only_minor_typos = False
        elif op["type"] == "missing":
            changed_expected.extend(op["expected"].split())
            only_minor_typos = False

    u_tok_set = {w.lower() for w in user_tokens}
    t_tok_set = {w.lower() for w in target_tokens}
    content_expected = [
        w for w in changed_expected
        if len(w) >= 3 and w.lower() not in FUNCTION_WORDS and w.lower() not in u_tok_set
    ]
    content_user = [
        w for w in changed_user
        if len(w) >= 3 and w.lower() not in FUNCTION_WORDS and w.lower() not in t_tok_set
    ]

    if not has_changes:
        return default_category, False, [], []

    if only_minor_typos:
        return "Орфография", True, [], []

    if is_word_order_error(user_tokens, target_tokens):
        return "Порядок слов", False, [], []

    changed_all = set(changed_user) | set(changed_expected)
    if changed_all and changed_all.issubset(ARTICLES):
        return "Артикли", False, [], []
    if changed_all & PREPOSITIONS and len(changed_all - PREPOSITIONS) == 0:
        return "Предлоги", False, [], []
    if has_inflection_error and len(content_expected) <= 1:
        return "Окончания и формы", False, content_expected, content_user

    # Vocabulary mismatch: user missed or replaced real content words (e.g. captures/hands vs covers/basics)
    if content_expected and not has_inflection_error:
        non_gram_miss = not (changed_all & MODALS) and not (changed_all & AUXILIARIES)
        if non_gram_miss or len(content_expected) >= 2:
            return "Лексика", False, content_expected, content_user

    if has_inflection_error:
        return "Окончания и формы", False, content_expected, content_user
    if changed_all & MODALS:
        return "Модальные", False, content_expected, content_user
    if changed_all & AUXILIARIES:
        return "Времена", False, content_expected, content_user
    if len(changed_user) == 1 and len(changed_expected) == 1 and levenshtein(changed_user[0], changed_expected[0]) <= 2:
        return "Орфография", False, [], []

    # Never falsely fall back to "Окончания и формы" when no ending error occurred
    safe_default = default_category or "Грамматика"
    if safe_default == "Окончания и формы" and not has_inflection_error:
        safe_default = "Лексика" if content_expected else "Конструкции"
    return safe_default, False, content_expected, content_user


def evaluate_answer(
    user_answer: str,
    target_text: str,
    alternatives: List[str] = None,
    language_code: str = "en",
    default_category: str = "Грамматика",
    mode: str = "typing",
) -> Dict[str, Any]:
    """
    Evaluate user's answer against target_text + alternatives.
    Returns:
      status: 'correct' | 'typo' | 'incorrect'
      score: 0..100
      matched_target: closest accepted string
      diff: list of diff tokens for inline UI rendering
      inferred_category: error category string
    """
    candidates = [target_text] + [a for a in (alternatives or []) if a and a.strip()]
    user_tokens = normalize_text(user_answer, language_code)

    if not user_tokens:
        return {
            "status": "incorrect",
            "is_correct": False,
            "score": 0.0,
            "matched_target": target_text,
            "diff": [{"type": "missing", "expected": target_text}],
            "inferred_category": default_category,
            "feedback_short": "Ответ пуст — попробуйте ввести или произнести фразу.",
        }

    best_score = -1.0
    best_diff: List[Dict[str, str]] = []
    best_target = target_text
    best_target_tokens: List[str] = []

    for cand in candidates:
        cand_tokens = normalize_text(cand, language_code)
        diff_ops, score = compute_word_diff(user_tokens, cand_tokens)
        if score > best_score:
            best_score = score
            best_diff = diff_ops
            best_target = cand
            best_target_tokens = cand_tokens

    if best_score == 100.0:
        return {
            "status": "correct",
            "is_correct": True,
            "score": 100.0,
            "matched_target": best_target,
            "diff": best_diff,
            "inferred_category": default_category,
            "feedback_short": "Отлично! Точное совпадение.",
        }

    inferred_cat, is_minor_typo, missing_vocab, wrong_vocab = detect_error_category(
        best_diff, user_tokens, best_target_tokens, default_category
    )
    dynamic_explanation_ru = ""
    if inferred_cat == "Лексика" and missing_vocab:
        exp_str = ", ".join(dict.fromkeys(missing_vocab[:4]))
        usr_str = ", ".join(dict.fromkeys(wrong_vocab[:3]))
        dynamic_explanation_ru = (
            f"Ошибка в подборе лексики (а не в грамматике): вместо «{usr_str}» здесь точнее «{exp_str}»."
            if usr_str
            else f"Ошибка в подборе лексики: не хватило ключевых слов «{exp_str}»."
        )

    # Speaking / shadowing has slightly higher tolerance for recognition glitches
    if mode in ("speaking", "shadowing") and best_score >= 90.0:
        return {
            "status": "correct",
            "is_correct": True,
            "score": best_score,
            "matched_target": best_target,
            "diff": best_diff,
            "inferred_category": inferred_cat,
            "feedback_short": f"Отличное произношение! Точность распознавания: {best_score:.0f}%.",
        }

    if is_minor_typo:
        return {
            "status": "typo",
            "is_correct": True,
            "score": best_score,
            "matched_target": best_target,
            "diff": best_diff,
            "inferred_category": "Орфография",
            "feedback_short": "Засчитано с небольшой опечаткой — обратите внимание на написание.",
        }

    return {
        "status": "incorrect",
        "is_correct": False,
        "score": best_score,
        "matched_target": best_target,
        "diff": best_diff,
        "inferred_category": inferred_cat,
        "missing_vocab": missing_vocab,
        "wrong_vocab": wrong_vocab,
        "dynamic_explanation_ru": dynamic_explanation_ru,
        "feedback_short": f"Есть неточность ({inferred_cat}). Разберите отличие ниже.",
    }
