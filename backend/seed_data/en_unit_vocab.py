"""
Curated per-unit Quizlet vocabulary sets for every chapter of the Textbook (Units 1..30 + DE A1).
- Adds 72 fresh, high-value starter/intermediate words for Units 1-6 (12 per unit) + 8 DE A1 words.
- Deterministically maps 12 distinct, relevant vocabulary cards to EVERY single one of the 31 chapters
  so every unit has its own Quizlet-style Learn & SRS deck.
"""

from typing import Any, Dict, List


def _v(
    term: str,
    ru: str,
    ex_en: str,
    ex_ru: str,
    tag: str,
    level: str,
    pos: str = "phrase",
    lang: str = "en",
) -> Dict[str, Any]:
    return {
        "language_code": lang,
        "term": term,
        "translation_ru": ru,
        "ipa": "",
        "part_of_speech": pos,
        "example_target": ex_en,
        "example_ru": ex_ru,
        "topic_tag": tag,
        "level": level,
    }


UNIT_STARTER_VOCABULARY: List[Dict[str, Any]] = [
    # ---- Unit 1: Present Simple & Daily/Study Foundations (A1) ----
    _v("habit", "привычка", "Studying twenty minutes a day is a great habit.", "Учиться по двадцать минут в день — отличная привычка.", "Unit 1 · База A1", "A1", "noun"),
    _v("schedule", "расписание, график", "My university schedule changes every semester.", "Моё университетское расписание меняется каждый семестр.", "Unit 1 · База A1", "A1", "noun"),
    _v("attend a lecture", "посещать лекцию", "I attend three lectures on Mondays.", "По понедельникам я посещаю три лекции.", "Unit 1 · База A1", "A1", "phrase"),
    _v("take notes", "вести конспект, записывать", "She always takes notes during class.", "Она всегда ведёт конспект на занятиях.", "Unit 1 · База A1", "A1", "phrase"),
    _v("rarely", "редко", "He is rarely late for morning meetings.", "Он редко опаздывает на утренние встречи.", "Unit 1 · База A1", "A1", "adverb"),
    _v("usually", "обычно", "We usually meet on campus before the seminar.", "Мы обычно встречаемся в кампусе перед семинаром.", "Unit 1 · База A1", "A1", "adverb"),
    _v("weekday", "будний день", "I don't stay up late on weekdays.", "По будням я не ложусь поздно.", "Unit 1 · База A1", "A1", "noun"),
    _v("review", "повторять, просматривать", "I review my flashcards every evening.", "Я повторяю карточки каждый вечер.", "Unit 1 · База A1", "A1", "verb"),
    _v("deadline", "крайний срок, дедлайн", "They never miss project deadlines.", "Они никогда не пропускают дедлайны по проектам.", "Unit 1 · База A1", "A1", "noun"),
    _v("commute", "дорога на учёбу/работу; ездить туда", "My daily commute to JKU takes fifteen minutes.", "Моя ежедневная дорога в JKU занимает пятнадцать минут.", "Unit 1 · База A1", "A1", "noun/verb"),
    _v("prefer", "предпочитать", "I prefer studying in a quiet library.", "Я предпочитаю заниматься в тихой библиотеке.", "Unit 1 · База A1", "A1", "verb"),
    _v("assignment", "учебное задание", "This weekly assignment takes about two hours.", "Это еженедельное задание занимает около двух часов.", "Unit 1 · База A1", "A1", "noun"),

    # ---- Unit 2: Past Simple vs Future (A2) ----
    _v("accomplish", "выполнить, достичь", "I accomplished all my study goals yesterday.", "Вчера я выполнил все свои учебные цели.", "Unit 2 · Прошлое и будущее A2", "A2", "verb"),
    _v("postpone", "отложить, перенести", "We postponed the meeting until Friday.", "Мы перенесли встречу на пятницу.", "Unit 2 · Прошлое и будущее A2", "A2", "verb"),
    _v("arrange", "организовать, договориться", "I arranged a study session with my classmates.", "Я договорился об учебной встрече с одногруппниками.", "Unit 2 · Прошлое и будущее A2", "A2", "verb"),
    _v("expect", "ожидать", "I expect the exam results will arrive tomorrow.", "Я ожидаю, что результаты экзамена придут завтра.", "Unit 2 · Прошлое и будущее A2", "A2", "verb"),
    _v("intend to", "намереваться", "Next month I intend to read a book in English.", "В следующем месяце я намерен прочитать книгу на английском.", "Unit 2 · Прошлое и будущее A2", "A2", "phrase"),
    _v("eventually", "в конце концов, в итоге", "Eventually we found the bug in the code.", "В итоге мы нашли баг в коде.", "Unit 2 · Прошлое и будущее A2", "A2", "adverb"),
    _v("in advance", "заранее", "Book your train tickets in advance to save money.", "Бронируй билеты на поезд заранее, чтобы сэкономить.", "Unit 2 · Прошлое и будущее A2", "A2", "phrase"),
    _v("run out of", "закончиться (о запасах, времени)", "We ran out of time during the math test.", "У нас закончилось время во время теста по математике.", "Unit 2 · Прошлое и будущее A2", "A2", "phrasal verb"),
    _v("decide on", "остановиться на (выборе)", "She decided on a topic for her final project.", "Она остановилась на теме для своего финального проекта.", "Unit 2 · Прошлое и будущее A2", "A2", "phrasal verb"),
    _v("look forward to", "с нетерпением ждать", "I am looking forward to the summer break.", "Я с нетерпением жду летних каникул.", "Unit 2 · Прошлое и будущее A2", "A2", "phrasal verb"),
    _v("shortly", "вскоре, скоро", "The lecture will begin shortly.", "Лекция скоро начнётся.", "Unit 2 · Прошлое и будущее A2", "A2", "adverb"),
    _v("previous", "предыдущий", "The previous chapter was easier than this one.", "Предыдущая глава была проще этой.", "Unit 2 · Прошлое и будущее A2", "A2", "adjective"),

    # ---- Unit 3: Present Perfect vs Past Simple (B1) ----
    _v("experience", "опыт; испытывать", "I have gained valuable experience in Python.", "Я получил ценный опыт в Python.", "Unit 3 · Present Perfect B1", "B1", "noun/verb"),
    _v("recently", "недавно", "Have you read any good papers recently?", "Ты читал какие-нибудь хорошие статьи недавно?", "Unit 3 · Present Perfect B1", "B1", "adverb"),
    _v("so far", "пока что, на данный момент", "So far, I have completed three chapters.", "На данный момент я прошёл три главы.", "Unit 3 · Present Perfect B1", "B1", "phrase"),
    _v("achieve", "достигать", "She has achieved a B2 level in six months.", "Она достигла уровня B2 за шесть месяцев.", "Unit 3 · Present Perfect B1", "B1", "verb"),
    _v("improve", "улучшать(ся)", "My listening skills have improved dramatically.", "Мои навыки аудирования заметно улучшились.", "Unit 3 · Present Perfect B1", "B1", "verb"),
    _v("since then", "с тех пор", "I moved to Linz in 2024 and have lived here since then.", "Я переехал в Линц в 2024 году и живу здесь с тех пор.", "Unit 3 · Present Perfect B1", "B1", "phrase"),
    _v("ever since", "с самого того момента", "Ever since I started practicing daily, speaking feels easier.", "С тех пор как я начал заниматься каждый день, говорить стало легче.", "Unit 3 · Present Perfect B1", "B1", "phrase"),
    _v("over the past year", "за последний год", "AI models have evolved rapidly over the past year.", "Модели ИИ стремительно развились за последний год.", "Unit 3 · Present Perfect B1", "B1", "phrase"),
    _v("not yet", "ещё нет", "I haven't submitted the lab report yet.", "Я ещё не сдал отчёт по лабораторной.", "Unit 3 · Present Perfect B1", "B1", "phrase"),
    _v("complete", "завершить, выполнить", "He has already completed all the coding tasks.", "Он уже выполнил все задания по программированию.", "Unit 3 · Present Perfect B1", "B1", "verb"),
    _v("for ages", "целую вечность, очень давно", "I haven't seen my school friends for ages.", "Я сто лет не видел школьных друзей.", "Unit 3 · Present Perfect B1", "B1", "phrase"),
    _v("milestone", "важный этап, веха", "Finishing the first part of the textbook is a big milestone.", "Завершение первой части учебника — важная веха.", "Unit 3 · Present Perfect B1", "B1", "noun"),

    # ---- Unit 4: Continuous & Narrative Tenses (B1) ----
    _v("meanwhile", "тем временем", "I was writing the essay; meanwhile, my laptop was updating.", "Я писал эссе; тем временем ноутбук обновлялся.", "Unit 4 · Narrative B1", "B1", "adverb"),
    _v("suddenly", "внезапно, вдруг", "Suddenly, the power went out in the building.", "Внезапно в здании отключилось электричество.", "Unit 4 · Narrative B1", "B1", "adverb"),
    _v("interrupt", "прерывать, перебивать", "A phone call interrupted my study session.", "Телефонный звонок прервал моё занятие.", "Unit 4 · Narrative B1", "B1", "verb"),
    _v("realize", "осознать, понять", "I realized I had forgotten to save the file.", "Я осознал, что забыл сохранить файл.", "Unit 4 · Narrative B1", "B1", "verb"),
    _v("notice", "замечать", "Did you notice the typo in the formula?", "Ты заметил опечатку в формуле?", "Unit 4 · Narrative B1", "B1", "verb"),
    _v("at that moment", "в тот самый момент", "At that moment, everything finally clicked.", "В тот самый момент всё наконец встало на свои места.", "Unit 4 · Narrative B1", "B1", "phrase"),
    _v("gradually", "постепенно", "Gradually, the fog cleared over the Danube.", "Постепенно туман над Дунаем рассеялся.", "Unit 4 · Narrative B1", "B1", "adverb"),
    _v("background", "фон; предыстория", "Music was playing softly in the background.", "На фоне тихо играла музыка.", "Unit 4 · Narrative B1", "B1", "noun"),
    _v("in the middle of", "посреди (процесса)", "She called me in the middle of a coding interview.", "Она позвонила мне посреди технического собеседования.", "Unit 4 · Narrative B1", "B1", "phrase"),
    _v("recover", "восстановить(ся)", "Thankfully, the editor recovered my unsaved draft.", "К счастью, редактор восстановил мой несохранённый черновик.", "Unit 4 · Narrative B1", "B1", "verb"),
    _v("by the time", "к тому времени как", "By the time I arrived, the seminar had already started.", "К тому времени как я пришёл, семинар уже начался.", "Unit 4 · Narrative B1", "B1", "phrase"),
    _v("unexpectedly", "неожиданно", "The experiment ended unexpectedly due to memory limits.", "Эксперимент неожиданно прервался из-за нехватки памяти.", "Unit 4 · Narrative B1", "B1", "adverb"),

    # ---- Unit 5: Modals (Obligation, Advice, Deduction) (B1) ----
    _v("obligation", "обязанность, обязательство", "Students have an obligation to cite their sources.", "Студенты обязаны указывать источники.", "Unit 5 · Модальные B1", "B1", "noun"),
    _v("essential", "крайне важный, необходимый", "Sleep is essential before a difficult exam.", "Сон крайне важен перед сложным экзаменом.", "Unit 5 · Модальные B1", "B1", "adjective"),
    _v("optional", "необязательный, по желанию", "Attendance at the bonus workshop is optional.", "Посещение дополнительного воркшопа необязательно.", "Unit 5 · Модальные B1", "B1", "adjective"),
    _v("be supposed to", "предполагается, что; должен по плану", "We are supposed to submit the code by midnight.", "Предполагается, что мы сдадим код до полуночи.", "Unit 5 · Модальные B1", "B1", "phrase"),
    _v("regret", "сожалеть; сожаление", "I regret not checking the input data earlier.", "Я жалею, что не проверил входные данные раньше.", "Unit 5 · Модальные B1", "B1", "verb/noun"),
    _v("recommend", "рекомендовать", "I strongly recommend reviewing mistakes twice.", "Я настоятельно рекомендую повторять ошибки дважды.", "Unit 5 · Модальные B1", "B1", "verb"),
    _v("certain", "уверенный, определённый", "He must be tired — I am certain he worked all night.", "Он наверняка устал — я уверен, что он работал всю ночь.", "Unit 5 · Модальные B1", "B1", "adjective"),
    _v("assume", "предполагать", "You shouldn't assume the dataset is clean.", "Не стоит предполагать, что датасет чистый.", "Unit 5 · Модальные B1", "B1", "verb"),
    _v("permission", "разрешение", "You must ask for permission before using the cluster.", "Нужно спросить разрешение перед использованием кластера.", "Unit 5 · Модальные B1", "B1", "noun"),
    _v("avoid", "избегать", "You ought to avoid cramming the night before.", "Тебе следует избегать зубрёжки в ночь перед экзаменом.", "Unit 5 · Модальные B1", "B1", "verb"),
    _v("likely", "вероятный, скорее всего", "This approach is likely to save us hours.", "Этот подход, скорее всего, сэкономит нам часы.", "Unit 5 · Модальные B1", "B1", "adjective"),
    _v("doubt", "сомневаться; сомнение", "I doubt that the server could have crashed by itself.", "Сомневаюсь, что сервер мог упасть сам по себе.", "Unit 5 · Модальные B1", "B1", "verb/noun"),

    # ---- Unit 6: Articles & Dependent Prepositions (B1) ----
    _v("depend on", "зависеть от", "Your progress depends on daily consistency.", "Твой прогресс зависит от ежедневного постоянства.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("focus on", "сосредоточиться на", "Let's focus on the most frequent mistakes first.", "Давай сначала сосредоточимся на самых частых ошибках.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("interested in", "заинтересованный в", "I am deeply interested in machine learning.", "Я глубоко интересуюсь машинным обучением.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("consist of", "состоять из", "The course consists of thirty structured units.", "Курс состоит из тридцати структурированных юнитов.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("familiar with", "знакомый с", "Are you familiar with linear algebra?", "Ты знаком с линейной алгеброй?", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("responsible for", "ответственный за", "Each teammate is responsible for one module.", "Каждый участник команды отвечает за один модуль.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("succeed in", "преуспеть в", "With steady practice, you will succeed in speaking fluently.", "С регулярной практикой ты преуспеешь в беглой речи.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("rely on", "полагаться на", "Do not rely on passive reading alone.", "Не полагайся только на пассивное чтение.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("apply for", "подавать заявку на", "She plans to apply for an AI internship in Austria.", "Она планирует податься на стажировку по ИИ в Австрии.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("aware of", "осведомлённый о, осознающий", "Be aware of subtle differences between prepositions.", "Учитывай тонкие различия между предлогами.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("benefit from", "извлекать пользу из", "Learners benefit from spaced repetition.", "Ученики извлекают большую пользу из интервального повторения.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),
    _v("capable of", "способный на", "Modern models are capable of summarizing long articles.", "Современные модели способны делать саммари длинных статей.", "Unit 6 · Артикли и предлоги B1", "B1", "phrase"),

    # ---- German Starter A1 (8 extra words to complement the 4 in de_starter.py -> 12 total) ----
    _v("die Prüfung", "экзамен", "Nächste Woche habe ich eine wichtige Prüfung.", "На следующей неделе у меня важный экзамен.", "Deutsch: Uni", "A1", "noun", lang="de"),
    _v("die Bibliothek", "библиотека", "Ich lerne oft in der Bibliothek an der JKU.", "Я часто учусь в библиотеке в JKU.", "Deutsch: Uni", "A1", "noun", lang="de"),
    _v("erklären", "объяснять", "Können Sie das bitte noch einmal erklären?", "Не могли бы вы объяснить это ещё раз?", "Deutsch: Alltag", "A1", "verb", lang="de"),
    _v("üben", "тренироваться, практиковать", "Ich übe jeden Tag zwanzig Minuten Deutsch.", "Я практикую немецкий по двадцать минут каждый день.", "Deutsch: Alltag", "A1", "verb", lang="de"),
    _v("der Termin", "встреча, запись, срок", "Ich habe morgen um zehn Uhr einen Termin.", "У меня завтра в десять часов встреча.", "Deutsch: Alltag", "A1", "noun", lang="de"),
    _v("wichtig", "важный", "Regelmäßiges Wiederholen ist sehr wichtig.", "Регулярное повторение очень важно.", "Deutsch: Alltag", "A1", "adjective", lang="de"),
    _v("die Aufgabe", "задание, задача", "Diese Aufgabe ist gar nicht so schwer.", "Эта задача вовсе не такая сложная.", "Deutsch: Uni", "A1", "noun", lang="de"),
    _v("verbessern", "улучшать", "Ich möchte mein Deutsch schnell verbessern.", "Я хочу быстро улучшить свой немецкий.", "Deutsch: Alltag", "A1", "verb", lang="de"),
]


# Tag + slice rules that give EVERY single one of the 31 textbook units its own distinct 12-word Quizlet deck
_UNIT_VOCAB_SELECTORS: Dict[str, List[tuple[str, int, int]]] = {
    # Part I (Units 1-7)
    "en_a1_foundations": [("Unit 1 · База A1", 0, 12)],
    "en_a2_past_future": [("Unit 2 · Прошлое и будущее A2", 0, 12)],
    "en_b1_perfect_vs_past": [("Unit 3 · Present Perfect B1", 0, 12)],
    "en_b1_continuous_narrative": [("Unit 4 · Narrative B1", 0, 12)],
    "en_b1_modals": [("Unit 5 · Модальные B1", 0, 12)],
    "en_b1_articles_preps": [("Unit 6 · Артикли и предлоги B1", 0, 12)],
    "en_b1_idioms_bridge": [("Идиомы B1", 0, 12)],
    # Part II (Units 8-13)
    "en_b2_passive_causative": [("Грамматика B2", 0, 6), ("Коллокации B1–B2", 0, 6)],
    "en_b2_gerund_infinitive": [("Грамматика B2", 6, 13), ("Коллокации B1–B2", 6, 11)],
    "en_b2_relative_participle": [("Коллокации B1–B2", 11, 23)],
    "en_b2_conditionals": [("Коллокации B1–B2", 23, 35)],
    "en_b2_connectors": [("Connectors", 0, 12)],
    "en_b2_idioms": [("Идиомы B2", 0, 12)],
    # Part III (Units 14-17)
    "en_c1_inversion": [("Коллокации C1", 0, 12)],
    "en_c1_cleft_emphasis": [("Коллокации C1", 12, 19), ("Connectors", 12, 17)],
    "en_c1_reported_hedging": [("Академический C1", 0, 12)],
    "en_c1_idioms_collocations": [("Идиомы C1", 0, 12)],
    # Part IV: JKU AI Track (Units 18-22)
    "jku_ai_ml": [("JKU: AI & ML", 0, 12)],
    "jku_math": [("JKU: Math", 0, 12)],
    "jku_stats": [("JKU: Probability & Stats", 0, 12)],
    "jku_algo_ds": [("JKU: Algorithms & DS", 0, 12)],
    "jku_academic": [("Academic English", 0, 12)],
    # Part V: Advanced Everyday, Career, Debate & Study Lexis (Units 23-26)
    "en_lex_everyday_b2c1": [("Лексика для жизни B2–C1", 0, 12)],
    "en_lex_career_it": [("Карьера и IT", 0, 12)],
    "en_lex_debate_c1": [("Точная лексика C1", 0, 12)],
    "en_lex_study_life": [("Учёба и решения B2–C1", 0, 10), ("Фразовые глаголы", 0, 2)],
    # Part VI: C2 Proficiency Mastery (Units 27-30)
    "en_c2_ellipsis_fronting": [("C2 Синтаксис и стиль", 0, 11), ("Идиомы C1", 12, 13)],
    "en_c2_inversion_participles": [("Коллокации Academic & AI", 0, 12)],
    "en_c2_nuance_modality": [("C2 Дипломатия и модальность", 0, 12)],
    "en_c2_idioms_rhetoric": [("Идиомы и риторика C2", 0, 12)],
    # German A1
    "de_a1_start": [("Deutsch: Uni", 0, 6), ("Deutsch: Alltag", 0, 6)],
}


def build_unit_vocab_terms() -> Dict[str, List[str]]:
    """Build deterministic mapping topic_id -> list of 12 exact vocabulary terms."""
    from backend.seed_data.en_vocab import EN_VOCABULARY
    from backend.seed_data.en_expanded_units import EXPANDED_EN_VOCABULARY
    from backend.seed_data.en_collocations_idioms import EXPANDED_COLLOCATIONS_IDIOMS
    from backend.seed_data.en_lexical_units import LEXICAL_VOCABULARY
    from backend.seed_data.en_c2_units import C2_VOCABULARY
    from backend.seed_data.de_starter import DE_VOCABULARY

    all_v = (
        UNIT_STARTER_VOCABULARY
        + EN_VOCABULARY
        + EXPANDED_EN_VOCABULARY
        + EXPANDED_COLLOCATIONS_IDIOMS
        + LEXICAL_VOCABULARY
        + C2_VOCABULARY
        + DE_VOCABULARY
    )
    by_tag: Dict[str, List[str]] = {}
    seen_per_tag: Dict[str, set] = {}
    for v in all_v:
        tag = v.get("topic_tag", "")
        term = (v.get("term") or "").strip()
        if not term:
            continue
        s = seen_per_tag.setdefault(tag, set())
        if term.lower() in s:
            continue
        s.add(term.lower())
        by_tag.setdefault(tag, []).append(term)

    out: Dict[str, List[str]] = {}
    for tid, rules in _UNIT_VOCAB_SELECTORS.items():
        terms: List[str] = []
        seen_t: set = set()
        for tag, start, end in rules:
            for t in by_tag.get(tag, [])[start:end]:
                if t.lower() not in seen_t:
                    seen_t.add(t.lower())
                    terms.append(t)
        out[tid] = terms
    return out
