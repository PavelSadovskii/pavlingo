"""
German (DE) Starter Language Pack — demonstrates full multi-language extensibility:
- Articles with gender tags (der / die / das)
- Plural forms & strong verb forms
- Special characters (ä, ö, ü, ß)
- Everyday Austrian / Linz & University starter phrases
"""

DE_TOPICS = [
    {
        "id": "de_a1_start",
        "language_code": "de",
        "track": "cefr",
        "level": "A1",
        "category": "Deutsch • Старт A1",
        "title": "Знакомство, учёба в Линце и порядок слов (V2)",
        "subtitle": "Стартовый модуль немецкого — глагол всегда на 2-м месте!",
        "icon": "sparkles",
        "sort_order": 1,
        "theory_md": """### Главное правило немецкого предложения (V2)
В немецком утвердительном предложении **спрягаемый глагол всегда стоит на 2-м месте**:
* `Ich **studiere** Künstliche Intelligenz in Linz.`
* `Heute **habe** ich zwei Vorlesungen.` *(На 1-м месте «Heute», значит глагол «habe» сразу на 2-м!)*

### Умлауты и ß
В тренажёре ниже под полем ввода автоматически появляется панель быстрого ввода **`ä ö ü ß`**.""",
        "key_patterns": [
            "Position 2 = Verb (immer!)",
            "Ich studiere ... an der JKU",
            "der (муж.) / die (жен.) / das (сред.)",
        ],
    },
]

DE_EXERCISES = [
    {
        "id": "de_a1_1",
        "topic_id": "de_a1_start",
        "language_code": "de",
        "prompt_ru": "Я изучаю искусственный интеллект в университете в Линце.",
        "target_text": "Ich studiere Künstliche Intelligenz an der Universität in Linz.",
        "alternatives": ["Ich studiere Künstliche Intelligenz an der JKU in Linz."],
        "native_variant": "Ich studiere Artificial Intelligence an der JKU in Linz.",
        "hint": "Ich studiere ... an der Universität (ä/ü через панель)",
        "explanation_ru": "«В университете» по-немецки — «an der Universität» (Dativ, ж.р. die → der).",
        "error_category": "Предлоги",
        "cloze_sentence": "Ich ___ Künstliche Intelligenz an der Universität in Linz.",
        "cloze_answer": "studiere",
        "difficulty": "A1",
    },
    {
        "id": "de_a1_2",
        "topic_id": "de_a1_start",
        "language_code": "de",
        "prompt_ru": "Сегодня у меня две лекции по математике.",
        "target_text": "Heute habe ich zwei Vorlesungen in Mathematik.",
        "alternatives": ["Heute habe ich zwei Mathe-Vorlesungen."],
        "native_variant": "Heute hab ich zwei Mathe-Vorlesungen.",
        "hint": "Heute + habe + ich (глагол на 2-м месте!)",
        "explanation_ru": "Если в начале стоит «Heute», подлежащее «ich» уходит после глагола «habe» (правило V2).",
        "error_category": "Порядок слов",
        "cloze_sentence": "Heute ___ ich zwei Vorlesungen in Mathematik.",
        "cloze_answer": "habe",
        "difficulty": "A1",
    },
    {
        "id": "de_a1_3",
        "topic_id": "de_a1_start",
        "language_code": "de",
        "prompt_ru": "Не могли бы вы говорить немного медленнее, пожалуйста?",
        "target_text": "Könnten Sie bitte etwas langsamer sprechen?",
        "alternatives": ["Können Sie bitte langsamer sprechen?"],
        "native_variant": "Könnten Sie das bitte etwas langsamer wiederholen?",
        "hint": "Könnten Sie ... sprechen? (модальный глагол → инфинитив в конец)",
        "explanation_ru": "С модальными глаголами (können, möchten, müssen) второй глагол всегда уходит в самый конец фразы.",
        "error_category": "Порядок слов",
        "cloze_sentence": "Könnten Sie bitte etwas langsamer ___?",
        "cloze_answer": "sprechen",
        "difficulty": "A1",
    },
]

DE_VOCABULARY = [
    {
        "language_code": "de",
        "term": "die Vorlesung",
        "translation_ru": "лекция (в университете)",
        "ipa": "/ˈfoːɐ̯leːzʊŋ/",
        "part_of_speech": "noun",
        "gender": "die",
        "plural_form": "die Vorlesungen",
        "example_target": "Die Vorlesung beginnt um neun Uhr.",
        "example_ru": "Лекция начинается в девять часов.",
        "topic_tag": "Deutsch: Uni",
        "level": "A1",
    },
    {
        "language_code": "de",
        "term": "der Algorithmus",
        "translation_ru": "алгоритм",
        "ipa": "/alɡoˈʁɪtmʊs/",
        "part_of_speech": "noun",
        "gender": "der",
        "plural_form": "die Algorithmen",
        "example_target": "Dieser Algorithmus ist sehr effizient.",
        "example_ru": "Этот алгоритм очень эффективен.",
        "topic_tag": "Deutsch: Uni",
        "level": "A2",
    },
    {
        "language_code": "de",
        "term": "das Beispiel",
        "translation_ru": "пример",
        "ipa": "/ˈbaɪ̯ʃpiːl/",
        "part_of_speech": "noun",
        "gender": "das",
        "plural_form": "die Beispiele",
        "example_target": "Können Sie ein einfaches Beispiel geben?",
        "example_ru": "Можете привести простой пример?",
        "topic_tag": "Deutsch: Alltag",
        "level": "A1",
    },
    {
        "language_code": "de",
        "term": "verstehen",
        "translation_ru": "понимать",
        "ipa": "/fɛɐ̯ˈʃteːən/",
        "part_of_speech": "verb",
        "verb_forms": "versteht – verstand – hat verstanden",
        "example_target": "Ich habe den Beweis endlich verstanden.",
        "example_ru": "Я наконец понял это доказательство.",
        "topic_tag": "Deutsch: Alltag",
        "level": "A1",
    },
]
