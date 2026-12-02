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


def detect_error_category(
    diff_ops: List[Dict[str, str]],
    user_tokens: List[str],
    target_tokens: List[str],
    default_category: str = "Грамматика",
) -> Tuple[str, bool]:
    """Infer error category and whether the error is purely a minor spelling typo."""
    changed_user: List[str] = []
    changed_expected: List[str] = []
    only_minor_typos = True
    has_changes = False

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
                dist = levenshtein(u_words[0], e_words[0])
                if not (dist <= 1 and len(e_words[0]) >= 4):
                    only_minor_typos = False
            else:
                only_minor_typos = False
        elif op["type"] == "extra":
            changed_user.extend(op["user"].split())
            only_minor_typos = False
        elif op["type"] == "missing":
            changed_expected.extend(op["expected"].split())
            only_minor_typos = False

    if not has_changes:
        return default_category, False

    if only_minor_typos:
        return "Орфография", True

    # Check word order (same multiset of tokens in different order)
    if sorted(user_tokens) == sorted(target_tokens):
        return "Порядок слов", False

    changed_all = set(changed_user) | set(changed_expected)
    if changed_all and changed_all.issubset(ARTICLES):
        return "Артикли", False
    if changed_all & PREPOSITIONS and len(changed_all - PREPOSITIONS) == 0:
        return "Предлоги", False
    if changed_all & AUXILIARIES:
        return "Времена", False
    if len(changed_user) == 1 and len(changed_expected) == 1 and levenshtein(changed_user[0], changed_expected[0]) <= 2:
        return "Орфография", False

    return default_category or "Грамматика", False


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

    inferred_cat, is_minor_typo = detect_error_category(
        best_diff, user_tokens, best_target_tokens, default_category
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
        "feedback_short": f"Есть неточность ({inferred_cat}). Разберите отличие ниже.",
    }
