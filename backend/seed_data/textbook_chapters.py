"""
Oxford & Harvard-inspired Structured Interactive Textbook Chapters.
Inspired by open-access pedagogical principles from:
- Oxford English Grammar Course / Oxford Practice Grammar (M. Swan, G. Yule)
- Cambridge Academic English & Grammar for Academic Purposes
- Harvard College Writing Center (Concision, Cohesion, Hedging, Academic Style)

Every chapter includes:
- unit_number, part_title, source_inspiration
- why_when: communicative purpose, register, when & why natives use it
- formulas: visual structural blueprints (including normal -> transformed comparisons)
- examples: annotated live examples with highlighted grammar, RU translation, nuance & TTS
- common_mistakes: classic traps for Russian speakers (❌ vs ✅ + why)
- academic_tip: university / career / interview usage note
- concept_checks: 3-4 interactive multiple-choice mastery checks right after theory
"""

TEXTBOOK_CHAPTERS = {
    "en_a1_foundations": {
        "unit_number": 1,
        "part_title": "Часть I · Архитектура английского предложения (A1–B1)",
        "source_inspiration": "Oxford English Grammar Course (Basic–Intermediate)",
        "reading_minutes": 4,
        "why_when": (
            "В русском языке порядок слов свободный — смысл передаётся окончаниями («Я люблю кофе» и «Кофе люблю я» понятны одинаково). "
            "В английском почти нет падежных окончаний, поэтому роль каждого слова определяется его **строгим местом** в предложении. "
            "Present Simple используется не для того, что происходит прямо сейчас, а для **постоянных фактов, законов природы, расписаний и регулярных привычек**."
        ),
        "formulas": [
            {
                "title": "Утверждение (прямой порядок SVO)",
                "pattern": "Subject + Verb(+s/es) + Object + Place + Time",
                "normal": "Я изучаю ИИ в Линце каждый день.",
                "transformed": "I study AI in Linz every day.",
                "note": "Для he / she / it к глаголу всегда добавляется -s/-es: He works, The model learns."
            },
            {
                "title": "Вопрос и отрицание (помощник do / does)",
                "pattern": "Do / Does + Subject + V1 (без -s)?",
                "normal": "Does he works here? (❌)",
                "transformed": "Does he work here? (✅)",
                "note": "Когда появляется does, окончание -s «переезжает» на него — основной глагол остаётся в чистой форме V1."
            },
            {
                "title": "Глагол-связка be (когда нет действия)",
                "pattern": "Subject + am / is / are + Adjective / Noun",
                "normal": "Он инженер. (в русском глагола нет)",
                "transformed": "He is an engineer.",
                "note": "В английском предложении ВСЕГДА должен быть глагол. Но нельзя ставить am/is/are перед обычным смысловым глаголом!"
            }
        ],
        "examples": [
            {"en": "Water boils at 100 degrees Celsius.", "highlight": "boils", "ru": "Вода кипит при 100 градусах Цельсия.", "note": "Научный факт — всегда Present Simple.", "register": "Academic"},
            {"en": "She usually commutes to university by tram.", "highlight": "usually commutes", "ru": "Она обычно ездит в университет на трамвае.", "note": "Наречие частоты (usually, always, never) ставится ПЕРЕД смысловым глаголом.", "register": "Everyday"},
            {"en": "I completely agree with your point.", "highlight": "agree", "ru": "Я полностью согласен с твоим аргументом.", "note": "Agree — обычный глагол, поэтому НЕ «I am agree».", "register": "Everyday / Work"},
            {"en": "Does this lecture start at nine o'clock?", "highlight": "Does ... start", "ru": "Эта лекция начинается в девять часов?", "note": "Расписание транспорта и лекций — Present Simple.", "register": "University"},
            {"en": "He is rarely late for meetings.", "highlight": "is rarely", "ru": "Он редко опаздывает на встречи.", "note": "После глагола be наречие частоты ставится ПОСЛЕ него (is rarely).", "register": "Work"}
        ],
        "common_mistakes": [
            {"wrong": "I am agree with you.", "right": "I agree with you.", "why": "«Agree» — это глагол («соглашаться»), а не прилагательное. Связка am здесь лишняя."},
            {"wrong": "Does she lives in Austria?", "right": "Does she live in Austria?", "why": "Окончание -s уже забрал на себя вспомогательный глагол Does."},
            {"wrong": "Always I drink coffee in the morning.", "right": "I always drink coffee in the morning.", "why": "Наречие частоты стоит между подлежащим и смысловым глаголом."}
        ],
        "academic_tip": "В научных статьях (Harvard & Oxford Academic Style) Present Simple — главное время для описания общепринятых фактов, структуры вашей работы («Section 2 introduces our method…») и выводов, которые остаются верными всегда.",
        "concept_checks": [
            {
                "question": "Какое предложение построено грамматически безупречно?",
                "options": ["I am completely agree with this idea.", "I completely agree with this idea.", "I agree completely am with this idea.", "Does I agree with this idea?"],
                "correct_idx": 1,
                "explanation": "Agree — смысловой глагол, ему не нужен am. Наречие completely естественно стоит перед глаголом."
            },
            {
                "question": "Выберите правильный вопрос в Present Simple:",
                "options": ["Does the algorithm converges fast?", "Is the algorithm converge fast?", "Does the algorithm converge fast?", "Do the algorithm converge fast?"],
                "correct_idx": 2,
                "explanation": "Algorithm = it → нужен Does, а сам глагол converge теряет окончание -s."
            },
            {
                "question": "Куда правильно поставить наречие частоты «never» в фразе с глаголом be?",
                "options": ["He never is tired.", "He is never tired.", "Never he is tired.", "He is tired never."],
                "correct_idx": 1,
                "explanation": "С обычными глаголами наречие стоит ДО глагола (He never sleeps), но с глаголом be — ПОСЛЕ него (He is never tired)."
            }
        ]
    },

    "en_a2_past_future": {
        "unit_number": 2,
        "part_title": "Часть I · Архитектура английского предложения (A1–B1)",
        "source_inspiration": "Oxford Practice Grammar (Basic & Intermediate)",
        "reading_minutes": 4,
        "why_when": (
            "В русском языке у нас одно «будущее время» («я сделаю»), а в английском выбор между **will**, **be going to** и **Present Continuous** "
            "показывает, **насколько заранее принято решение**. То же с прошлым: **Past Simple** жёстко фиксирует завершённое событие в закрытом отрезке прошлого."
        ),
        "formulas": [
            {
                "title": "Past Simple (закрытое прошлое)",
                "pattern": "Subject + V2 (-ed / 2-я форма) | Did + Subject + V1?",
                "normal": "Did you went to the lab? (❌)",
                "transformed": "Did you go to the lab? (✅)",
                "note": "Маркеры: yesterday, last week, two days ago, in 2024, when I was a child."
            },
            {
                "title": "be going to (заранее продуманный план / очевидный прогноз)",
                "pattern": "Subject + am/is/are + going to + V1",
                "normal": "Я решил ещё вчера повторить статистику.",
                "transformed": "I'm going to review statistics tonight.",
                "note": "Также используется, когда прогноз виден прямо сейчас: Look at those clouds — it's going to rain!"
            },
            {
                "title": "will (спонтанное решение прямо сейчас / обещание)",
                "pattern": "Subject + will ('ll) + V1",
                "normal": "Ой, файл не прикрепился — сейчас отправлю!",
                "transformed": "Oh, I'll send you the file right now!",
                "note": "Используем will для решений в момент речи, обещаний (I'll help you) и личных прогнозов (I think it will work)."
            }
        ],
        "examples": [
            {"en": "We submitted the lab report two hours ago.", "highlight": "submitted ... two hours ago", "ru": "Мы сдали лабораторный отчёт два часа назад.", "note": "Точное время в прошлом (two hours ago) → строго Past Simple.", "register": "University"},
            {"en": "I'm going to apply for an AI internship this summer.", "highlight": "am going to apply", "ru": "Я собираюсь податься на стажировку по AI этим летом.", "note": "Решение уже обдумано заранее — используем be going to.", "register": "Career"},
            {"en": "Wait, I'll check the documentation for you.", "highlight": "'ll check", "ru": "Подожди, я сейчас проверю документацию для тебя.", "note": "Спонтанная помощь в момент речи → will.", "register": "Everyday"},
            {"en": "Did you manage to fix the bug yesterday?", "highlight": "Did you manage", "ru": "Тебе удалось вчера починить этот баг?", "note": "В вопросе did забирает прошедшее время, поэтому manage без -ed.", "register": "Work / Tech"}
        ],
        "common_mistakes": [
            {"wrong": "Did you finished the assignment?", "right": "Did you finish the assignment?", "why": "После did/didn't всегда используется начальная форма V1 без -ed."},
            {"wrong": "I will visit my parents next weekend (если билеты уже куплены).", "right": "I'm going to visit / I'm visiting my parents next weekend.", "why": "Для заранее спланированных поездок и договорённостей носители НЕ используют will."},
            {"wrong": "I'm going to send it now! (спонтанная реакция на просьбу)", "right": "I'll send it right now!", "why": "Спонтанное решение в секунду разговора всегда выражается через will ('ll)."}
        ],
        "academic_tip": "В разделе Methodology научных работ (Oxford Academic Writing) Past Simple — стандартное время для описания проведённых вами экспериментов: «We trained the network for 50 epochs and measured accuracy on the test split».",
        "concept_checks": [
            {
                "question": "Коллега говорит: «У меня не открывается слайд». Вы спонтанно решаете помочь. Что сказать?",
                "options": ["I'm going to send you a PDF.", "I'll send you a PDF right now.", "I sent you a PDF right now.", "I send you a PDF right now."],
                "correct_idx": 1,
                "explanation": "Решение принято прямо в момент речи (предложение помощи) → используется will ('ll)."
            },
            {
                "question": "Вы ещё на прошлой неделе решили выучить PyTorch на каникулах. Как сказать естественнее?",
                "options": ["I'm going to learn PyTorch during the break.", "I will learning PyTorch during the break.", "I did learn PyTorch during the break.", "I learn PyTorch during the break."],
                "correct_idx": 0,
                "explanation": "Заранее сформированное намерение/план передаётся через be going to + V1."
            },
            {
                "question": "Найдите ошибку в вопросе о прошлом:",
                "options": ["Did you see the email?", "Where did you go yesterday?", "Did he wrote the code himself?", "We didn't attend the seminar."],
                "correct_idx": 2,
                "explanation": "После did нужна 1-я форма глагола: Did he write (НЕ wrote)."
            }
        ]
    },

    "en_b1_perfect_vs_past": {
        "unit_number": 3,
        "part_title": "Часть I · Архитектура английского предложения (A1–B1)",
        "source_inspiration": "Oxford English Grammar Course (Intermediate) • M. Swan",
        "reading_minutes": 5,
        "why_when": (
            "Это **главная концептуальная разница** между русским и английским мышлением. В русском есть просто «я потерял ключи». "
            "В английском **Present Perfect (`have/has + V3`) — это НАСТОЯЩЕЕ время с оглядкой назад**: нас волнует **результат прямо сейчас** "
            "или **опыт за всю жизнь до сегодняшнего дня**. Как только вы называете закрытую точку прошлого («вчера», «в 2023», «утром»), "
            "мост в настоящее обрывается — и нужен **Past Simple**."
        ),
        "formulas": [
            {
                "title": "Present Perfect (связь с настоящим / опыт / незавершённый период)",
                "pattern": "Subject + have / has + V3 (Past Participle)",
                "normal": "Важен факт/результат сейчас (НЕ когда именно)",
                "transformed": "I have already solved this problem.",
                "note": "Спутники: ever, never, just, already, yet, recently, so far, since 2022, for 3 years, today / this week."
            },
            {
                "title": "Past Simple (закрытая точка в прошлом)",
                "pattern": "Subject + V2 + finished time marker",
                "normal": "Нас интересует КОГДА это случилось",
                "transformed": "I solved this problem yesterday.",
                "note": "С вопросом «When...?» почти всегда используется Past Simple: When did you move to Linz?"
            },
            {
                "title": "For vs Since (длительность vs точка старта)",
                "pattern": "for + отрезок времени | since + момент начала",
                "normal": "I live here since 2 years. (❌)",
                "transformed": "I have lived here for two years / since 2024. (✅)",
                "note": "Действие началось в прошлом и длится до сих пор → НЕ Present Simple, а Present Perfect!"
            }
        ],
        "examples": [
            {"en": "I have never been to Zurich, but I visited Vienna last month.", "highlight": "have never been ... visited ... last month", "ru": "Я никогда не был в Цюрихе, но ездил в Вену в прошлом месяце.", "note": "Идеальный контраст в одном предложении: опыт за всю жизнь (Present Perfect) vs конкретная дата (Past Simple).", "register": "Everyday"},
            {"en": "She has worked in this research lab since 2023.", "highlight": "has worked ... since 2023", "ru": "Она работает в этой лаборатории с 2023 года.", "note": "По-русски мы говорим в настоящем («работает»), а по-английски — Present Perfect, потому что это тянется из прошлого в сейчас!", "register": "Academic / Work"},
            {"en": "Have you finished reading the paper yet?", "highlight": "Have you finished ... yet", "ru": "Ты уже закончил читать статью?", "note": "Спрашиваем про результат к текущему моменту — Present Perfect + yet в конце вопроса.", "register": "University"},
            {"en": "Recent studies have shown that larger datasets improve robustness.", "highlight": "have shown", "ru": "Недавние исследования показали, что более крупные датасеты повышают устойчивость.", "note": "Классическая формула для обзора литературы (Literature Review) в научных статьях!", "register": "Academic"}
        ],
        "common_mistakes": [
            {"wrong": "I have seen him yesterday.", "right": "I saw him yesterday.", "why": "«Yesterday» — закрытый прошлый период; с ним Present Perfect строго запрещён."},
            {"wrong": "I study English for 5 years.", "right": "I have studied / have been studying English for 5 years.", "why": "Если указано, как долго действие уже тянется до настоящего момента (for/since), нужен Perfect."},
            {"wrong": "I never was in London.", "right": "I have never been to London.", "why": "Для жизненного опыта всегда have/has been TO (не was in)."}
        ],
        "academic_tip": "В англоязычных статьях (Oxford/Harvard Academic Style) используйте **Present Perfect** для общего тренда в науке («Several authors have proposed…»), а **Past Simple** — когда ссылаетесь на конкретное исследование с именем и годом («Vaswani et al. (2017) introduced the Transformer»).",
        "concept_checks": [
            {
                "question": "Выберите правильное предложение:",
                "options": ["I have graduated from school in 2022.", "I graduated from school in 2022.", "I did graduate since 2022.", "I have been graduating in 2022."],
                "correct_idx": 1,
                "explanation": "Указан конкретный закрытый год в прошлом (in 2022) → только Past Simple."
            },
            {
                "question": "Как правильно перевести «Я живу в Линце уже два года» (и всё ещё живу здесь)?",
                "options": ["I live in Linz for two years.", "I lived in Linz since two years.", "I have lived in Linz for two years.", "I am living in Linz from two years."],
                "correct_idx": 2,
                "explanation": "Действие началось в прошлом и продолжается сейчас + длительность (for two years) → Present Perfect."
            },
            {
                "question": "Какая фраза лучше подходит для Literature Review, когда год НЕ указан?",
                "options": ["Recent papers have demonstrated strong gains.", "Recent papers demonstrated strong gains yesterday.", "Recent papers are demonstrating strong gains in 2020.", "Recent papers have demonstrate strong gains."],
                "correct_idx": 0,
                "explanation": "Recent papers + актуальный сегодня вывод → Present Perfect (have demonstrated)."
            }
        ]
    },

    "en_b1_articles_preps": {
        "unit_number": 4,
        "part_title": "Часть I · Архитектура английского предложения (A1–B1)",
        "source_inspiration": "Oxford Learner's Grammar & Swan's Practical English Usage",
        "reading_minutes": 5,
        "why_when": (
            "Для русскоязычных артикли и предлоги — источник №1 мелких ошибок даже на уровне B2–C1. "
            "Но логика артиклей на самом деле простая: **a/an** отвечает на вопрос *«какой-то один из многих»* (вводим объект впервые), "
            "**the** — *«именно этот, ты знаешь какой»* (уже упомянут или единственный в контексте), а **нулевой артикль (Ø)** — *«понятие вообще / неисчисляемые / множественное в целом»*."
        ),
        "formulas": [
            {
                "title": "Три вопроса для выбора артикля (a / the / Ø)",
                "pattern": "Новый исчисляемый (1 шт.) → a/an | Конкретный / известный → the | В целом (мн. ч. / неисчисл.) → Ø",
                "normal": "I trained a model. The model converged quickly.",
                "transformed": "A model (впервые) → The model (та самая!) | Ø Neural networks need Ø data.",
                "note": "Слова advice, information, research, equipment, software, news, data (в обычной речи) — НЕИСЧИСЛЯЕМЫЕ: без a/an и без -s!"
            },
            {
                "title": "Глаголы БЕЗ предлога (русские кальки!)",
                "pattern": "discuss Ø | answer Ø | approach Ø | enter Ø | affect Ø | emphasize Ø",
                "normal": "discuss about / answer on / affect on (❌)",
                "transformed": "discuss the issue / answer the question / affect performance (✅)",
                "note": "В русском «обсуждать О / влиять НА», в английском — прямое дополнение без предлога."
            },
            {
                "title": "Обязательные предлоги (устойчивое управление)",
                "pattern": "depend ON | rely ON | focus ON | result IN | lead TO | consist OF | explain sth TO sb",
                "normal": "explain me / depend of / interested of (❌)",
                "transformed": "explain it to me / depend on / interested in (✅)",
                "note": "Учите глагол сразу «в сцепке» с его предлогом — как единое слово."
            }
        ],
        "examples": [
            {"en": "Could you explain this theorem to me again?", "highlight": "explain ... to me", "ru": "Не мог бы ты объяснить мне эту теорему ещё раз?", "note": "После explain адресат ВСЕГДА идёт с предлогом to: explain [что] to [кому].", "register": "University"},
            {"en": "Model accuracy depends heavily on the quality of the training data.", "highlight": "depends ... on ... the quality", "ru": "Точность модели сильно зависит от качества обучающих данных.", "note": "Depend ON + конкретное качество (of the training data → артикль the!).", "register": "Academic"},
            {"en": "Let's discuss the architecture before writing any code.", "highlight": "discuss the architecture", "ru": "Давай обсудим архитектуру, прежде чем писать код.", "note": "Никакого «about» после глагола discuss! (Но с существительным: a discussion about…).", "register": "Work / Tech"},
            {"en": "Thanks for the useful advice and information.", "highlight": "the useful advice and information", "ru": "Спасибо за полезный совет и информацию.", "note": "Advice и information неисчисляемые: никогда не говорим «an advice» или «informations».", "register": "Everyday"}
        ],
        "common_mistakes": [
            {"wrong": "We discussed about this problem in class.", "right": "We discussed this problem in class.", "why": "Глагол discuss переходный и не требует предлога about."},
            {"wrong": "It gave me a very useful information.", "right": "It gave me very useful information (или a piece of useful information).", "why": "Information — неисчисляемое существительное, артикль a с ним невозможен."},
            {"wrong": "The results depend of the learning rate.", "right": "The results depend on the learning rate.", "why": "Правильное управление: depend ON (не of / from)."}
        ],
        "academic_tip": "Золотое правило для академических текстов: если после существительного идёт уточнение `of ...` (например, *the impact of regularization*, *the convergence of the algorithm*), перед ним почти всегда требуется определённый артикль **the**!",
        "concept_checks": [
            {
                "question": "Выберите предложение БЕЗ ошибок в артиклях и предлогах:",
                "options": ["Professor explained me the gradient descent.", "Professor explained the gradient descent to me.", "Professor discussed about gradient descent with me.", "He gave me an useful advice."],
                "correct_idx": 1,
                "explanation": "Explain [something] TO [someone] — единственно верный шаблон."
            },
            {
                "question": "Какой артикль нужен: «___ machine learning requires large amounts of ___ data»?",
                "options": ["The / the", "A / a", "Ø (без артикля) / Ø (без артикля)", "The / a"],
                "correct_idx": 2,
                "explanation": "Оба понятия здесь абстрактные/неисчисляемые в самом общем смысле → нулевой артикль."
            },
            {
                "question": "Вставьте правильный предлог: «High variance often results ___ overfitting.»",
                "options": ["to", "of", "in", "on"],
                "correct_idx": 2,
                "explanation": "Result IN = приводить к (синоним lead TO). А result FROM = происходить из-за."
            }
        ]
    },

    "en_b2_conditionals": {
        "unit_number": 5,
        "part_title": "Часть II · Продвинутая грамматика (Oxford B2–C1)",
        "source_inspiration": "Oxford Practice Grammar (Advanced • G. Yule) & Cambridge B2–C1",
        "reading_minutes": 6,
        "why_when": (
            "Условные предложения позволяют выражать **причинно-следственные законы, реальные планы, гипотезы, сожаления о прошлом и их последствия в настоящем**. "
            "Главная трудность — в русском везде используется одна частица «бы», а в английском время глагола точно показывает, **реально ли условие и к какому времени (прошлое или сейчас) оно относится**."
        ),
        "formulas": [
            {
                "title": "Zero & 1st Conditional (реальные факты и реальное будущее)",
                "pattern": "0: If + V1, V1  |  1st: If + V1, will / can / might + V1",
                "normal": "If the loss will drop, we stop training. (❌)",
                "transformed": "If the loss drops, we will stop training. (✅)",
                "note": "После if, when, unless, as soon as в будущем значении НИКОГДА не ставим will!"
            },
            {
                "title": "2nd Conditional (воображаемое настоящее / маловероятное будущее)",
                "pattern": "If + Past Simple (V2 / were), Subject + would / could + V1",
                "normal": "Если бы у меня сейчас было больше GPU (но их нет)...",
                "transformed": "If I had more GPUs, I would train a larger model.",
                "note": "В академическом и грамотном стиле для всех лиц с глаголом be используется were: If I were you…"
            },
            {
                "title": "3rd Conditional (сожаление о прошлом — поезд уже ушёл)",
                "pattern": "If + had + V3, Subject + would have + V3",
                "normal": "Если бы мы вчера проверили логи, модель бы не упала.",
                "transformed": "If we had checked the logs, the training wouldn't have crashed.",
                "note": "Обе части в прошлом — ничего уже нельзя изменить."
            },
            {
                "title": "Mixed Conditional (прошлая причина → результат СЕЙЧАС!)",
                "pattern": "If + had + V3 (прошлое), Subject + would + V1 (сейчас / now)",
                "normal": "Если бы я начал готовиться раньше, я бы сейчас не нервничал.",
                "transformed": "If I had started preparing earlier, I wouldn't be nervous now.",
                "note": "Самый «вкусный» маркер уровня B2+/C1: левая часть из 3rd (had + V3), правая из 2nd (would + V1)!"
            }
        ],
        "examples": [
            {"en": "If you increase the regularization penalty, the weights shrink toward zero.", "highlight": "increase ... shrink", "ru": "Если увеличить штраф регуляризации, веса сжимаются к нулю.", "note": "Zero Conditional — математическая закономерность, верная всегда.", "register": "Academic"},
            {"en": "Unless we shuffle the dataset, the model will memorize the order.", "highlight": "Unless we shuffle ... will memorize", "ru": "Если мы не перемешаем датасет, модель запомнит порядок.", "note": "Unless = if ... not (после unless уже нет отрицания don't!).", "register": "Tech / Academic"},
            {"en": "If I were responsible for the curriculum, I would add more hands-on labs.", "highlight": "If I were ... would add", "ru": "Если бы я отвечал за учебный план, я бы добавил больше практических лабораторных.", "note": "2nd Conditional — гипотетическая ситуация в настоящем.", "register": "Formal / Spoken"},
            {"en": "If we had normalized the features beforehand, the optimizer would have converged twice as fast.", "highlight": "had normalized ... would have converged", "ru": "Если бы мы заранее нормализовали признаки, оптимизатор сошёлся бы вдвое быстрее.", "note": "3rd Conditional — анализ ошибки в прошлом эксперименте.", "register": "Academic"},
            {"en": "If he had accepted that offer in Vienna, he would be living there now.", "highlight": "had accepted ... would be living ... now", "ru": "Если бы он принял тот оффер в Вене, он бы сейчас жил там.", "note": "Mixed Conditional: прошлое решение → результат в настоящем.", "register": "Everyday / C1"}
        ],
        "common_mistakes": [
            {"wrong": "If I would have more time, I would read more papers.", "right": "If I had more time, I would read more papers.", "why": "В стандартном if-придаточном would не ставится — только во второй (главной) части!"},
            {"wrong": "Unless you don't fix the bug, it will fail.", "right": "Unless you fix the bug, it will fail.", "why": "Unless уже содержит в себе отрицание («если не»), двойное отрицание — ошибка."},
            {"wrong": "If I had started earlier, I wouldn't have been nervous now.", "right": "If I had started earlier, I wouldn't be nervous now.", "why": "Слово «now» указывает на результат в настоящем → во второй части нужно would + V1 (Mixed), а не would have + V3."}
        ],
        "academic_tip": "Для уровня C1 заменяйте обычное «if» на академические альтернативы: **provided that** (при условии, что), **assuming that** (предполагая, что), **in the event that** (в случае, если), а также используйте условную инверсию (*Had we…, Were we…*), которую вы изучите прямо в следующей главе!",
        "concept_checks": [
            {
                "question": "«Если бы я выучил эту тему вчера, я бы сейчас чувствовал себя увереннее». Какой тип Conditional?",
                "options": ["1st Conditional (will feel)", "2nd Conditional (If I learned..., I would feel)", "3rd Conditional (If I had learned..., I would have felt)", "Mixed Conditional (If I had learned..., I would feel now)"],
                "correct_idx": 3,
                "explanation": "Условие в прошлом (had learned yesterday), а следствие — прямо сейчас (would feel more confident now) → Mixed Conditional."
            },
            {
                "question": "Выберите грамматически правильную фразу с «unless»:",
                "options": ["Unless it doesn't rain, we'll walk.", "Unless it rains, we'll walk.", "Unless it will rain, we'll walk.", "Unless it rained, we will walk."],
                "correct_idx": 1,
                "explanation": "Unless = if ... not, и после него используется Present Simple (без don't и без will)."
            },
            {
                "question": "Исправьте ошибку: «If we would have used L2 regularization, accuracy would have improved.»",
                "options": ["If we used L2 regularization, accuracy would have improved.", "If we had used L2 regularization, accuracy would have improved.", "If we have used L2 regularization, accuracy will improve.", "Предложение уже верное."],
                "correct_idx": 1,
                "explanation": "В 3rd Conditional в if-части всегда Past Perfect (had + V3), а would have + V3 — только в главной части."
            }
        ]
    },

    "en_c1_inversion": {
        "unit_number": 6,
        "part_title": "Часть II · Продвинутая грамматика (Oxford B2–C1)",
        "source_inspiration": "Oxford English Grammar Course (Advanced • M. Swan) & Cambridge C1 Advanced",
        "reading_minutes": 6,
        "why_when": (
            "**Инверсия (Inversion)** — это вынос вспомогательного глагола ПЕРЕД подлежащим в утвердительном предложении (порядок слов как в вопросе, но в конце стоит точка!). "
            "**Зачем и когда используется:** когда вы хотите сделать **сильный смысловой акцент (эмфазу)**, добавить выразительности в речи на презентации/интервью или звучать **академично и убедительно** в эссе и научных статьях. "
            "Главный триггер: как только **отрицательное или ограничительное выражение** переносится в **самое начало предложения**, английский язык автоматически требует инверсии!"
        ),
        "formulas": [
            {
                "title": "1. Отрицательные / ограничительные наречия в начале",
                "pattern": "Never / Rarely / Seldom / Little / Nowhere + Aux (do/did/have/can/will) + Subject + Verb",
                "normal": "I have never seen such a clean mathematical proof.",
                "transformed": "Never have I seen such a clean mathematical proof.",
                "note": "Если в обычной фразе нет вспомогательного глагола (Past/Present Simple), его нужно ДОБАВИТЬ: We knew little → Little DID we know!"
            },
            {
                "title": "2. Not only ... but also (двойной акцент)",
                "pattern": "Not only + Aux + Subject + Verb, but (Subject) also + Verb",
                "normal": "The algorithm not only ran faster, but also used less memory.",
                "transformed": "Not only did the algorithm run faster, but it also used less memory.",
                "note": "Инверсия происходит ТОЛЬКО в первой части (с Not only). После did глагол возвращается в V1 (run, НЕ ran!)."
            },
            {
                "title": "3. «Отложенная инверсия»: Only after / Only when / Not until",
                "pattern": "Only after [условие / придаточное] + Aux + Subject + Verb (во ВТОРОЙ части!)",
                "normal": "The model converged only after we tuned the learning rate.",
                "transformed": "Only after we tuned the learning rate DID the model converge.",
                "note": "⚠️ Главная ловушка C1! Сразу после Only after / Only when / Not until идёт ОБЫЧНЫЙ порядок, а инверсия — в главной (второй) части!"
            },
            {
                "title": "4. Условная инверсия (без «if» — высший академический стиль)",
                "pattern": "1st: Should + S + V1  |  2nd: Were + S + (to V1)  |  3rd: Had + S + V3",
                "normal": "If we had checked the dataset earlier, we would have caught the leak.",
                "transformed": "Had we checked the dataset earlier, we would have caught the leak.",
                "note": "В отрицании NOT ставится ПОСЛЕ подлежащего, без сокращений: Had we NOT checked… (НЕ Hadn't we checked!)."
            },
            {
                "title": "5. Моментальное следование: No sooner ... than / Hardly ... when",
                "pattern": "No sooner had + S + V3 + THAN + Past Simple  |  Hardly had + S + V3 + WHEN + Past Simple",
                "normal": "As soon as we deployed the model, traffic spiked.",
                "transformed": "No sooner had we deployed the model than traffic spiked.",
                "note": "Запомните пары: No sooner → THAN, Hardly / Scarcely → WHEN."
            }
        ],
        "examples": [
            {"en": "Never have I encountered such an elegant derivation.", "highlight": "Never have I encountered", "ru": "Никогда ещё я не встречал настолько элегантного вывода формулы.", "note": "Сильный акцент на «никогда»: have встало перед I.", "register": "C1 / Formal"},
            {"en": "Not only does this approach reduce latency, but it also improves accuracy.", "highlight": "Not only does this approach reduce", "ru": "Этот подход не только снижает задержку, но и повышает точность.", "note": "Идеальная конструкция для введения и выводов (Abstract / Conclusion) вашей дипломной работы!", "register": "Academic"},
            {"en": "Little did we realize that the validation set overlapped with the training data.", "highlight": "Little did we realize", "ru": "Мы и не подозревали, что валидационная выборка пересекалась с обучающими данными.", "note": "С глаголами знания (know, realize, suspect) в Past Simple появляется did.", "register": "Storytelling / C1"},
            {"en": "Only after analyzing the error logs did the team identify the root cause.", "highlight": "Only after ... did the team identify", "ru": "Только проанализировав логи ошибок, команда выявила первопричину.", "note": "Отложенная инверсия: «did the team identify» стоит во второй части!", "register": "Work / Academic"},
            {"en": "Had we increased the batch size, training would have been significantly more stable.", "highlight": "Had we increased", "ru": "Если бы мы увеличили размер батча, обучение было бы значительно стабильнее.", "note": "Условная инверсия 3-го типа вместо «If we had increased» — звучит солидно и лаконично.", "register": "Academic / C1"},
            {"en": "Should you require any further clarification, please do not hesitate to contact me.", "highlight": "Should you require", "ru": "Если вам потребуются дополнительные пояснения, пожалуйста, свяжитесь со мной.", "note": "Классика деловых и университетских писем профессору (вместо If you should require).", "register": "Formal Email"}
        ],
        "common_mistakes": [
            {"wrong": "Not only the model ran faster, but it also saved memory.", "right": "Not only did the model run faster, but it also saved memory.", "why": "Если Not only стоит в начале фразы, ОБЯЗАТЕЛЬНА инверсия (did + Subject + V1)."},
            {"wrong": "Only when did we finish the test we saw the bug.", "right": "Only when we finished the test did we see the bug.", "why": "После Only when / Only after / Not until инверсия переносится в ГЛАВНУЮ (вторую) часть предложения!"},
            {"wrong": "Hadn't we tested the edge cases, the system would have crashed.", "right": "Had we not tested the edge cases, the system would have crashed.", "why": "В условной инверсии сокращения hadn't / weren't запрещены — всегда «Had we not…»."},
            {"wrong": "No sooner had I arrived when the lecture started.", "right": "No sooner had I arrived than the lecture started.", "why": "С No sooner (сравнительная степень) всегда идёт THAN (а WHEN идёт с Hardly/Scarcely)."}
        ],
        "academic_tip": "Совет Harvard Writing Center: не злоупотребляйте инверсией в каждом абзаце — она работает как «прожектор». Используйте 1–2 инверсии на эссе или презентацию (особенно `Not only does…`, `Only after… did…`, `Had we…`) — и ваш текст мгновенно читается на уровне C1–C2!",
        "concept_checks": [
            {
                "question": "Перестройте с инверсией: «We rarely observe linear separability in real-world data.»",
                "options": ["Rarely we observe linear separability…", "Rarely do we observe linear separability…", "Rarely are we observe linear separability…", "Rarely did we observed linear separability…"],
                "correct_idx": 1,
                "explanation": "В Present Simple (observe) при выносе Rarely в начало нужно добавить вспомогательный глагол do → Rarely do we observe."
            },
            {
                "question": "Где должна стоять инверсия с «Not until»?",
                "options": ["Not until did we check the weights we noticed the NaN.", "Not until we checked the weights did we notice the NaN.", "Not until we did check the weights we noticed the NaN.", "Not until checked we the weights did we notice the NaN."],
                "correct_idx": 1,
                "explanation": "Not until, Only when и Only after требуют «отложенной» инверсии — во ВТОРОЙ (главной) части: did we notice."
            },
            {
                "question": "Выберите правильную отрицательную условную инверсию (вместо «If she hadn't helped us…»):",
                "options": ["Hadn't she helped us, we would have failed.", "Had she not helped us, we would have failed.", "If had she not helped us, we would have failed.", "Did she not help us, we would have failed."],
                "correct_idx": 1,
                "explanation": "В условной инверсии 3-го типа if опускается, а not стоит отдельно после подлежащего: Had she not helped us…"
            },
            {
                "question": "Дополните пару: «No sooner had the server restarted ___ another request failed.»",
                "options": ["when", "then", "than", "that"],
                "correct_idx": 2,
                "explanation": "Sooner — сравнительная степень, поэтому всегда пара: No sooner … THAN."
            }
        ]
    },

    "en_b2_connectors": {
        "unit_number": 7,
        "part_title": "Часть II · Продвинутая грамматика (Oxford B2–C1)",
        "source_inspiration": "Harvard College Writing Center (Transitions) & Oxford Academic Phrasebank",
        "reading_minutes": 5,
        "why_when": (
            "Даже с идеальной грамматикой текст звучит на уровне B1, если предложения соединены только словами *and, but, so, because*. "
            "**Связки (Discourse Markers)** работают как дорожные знаки для читателя: они мгновенно показывают, где начинается **контраст, уступка, следствие или уточнение**. "
            "Главный секрет грамматики связок — знать, что именно идёт после каждой из них: **полное предложение (Subject + Verb)** или **существительное / V-ing**!"
        ),
        "formulas": [
            {
                "title": "Контраст: Although / Even though vs Despite / In spite of",
                "pattern": "Although + Subject + Verb  |  Despite + Noun / V-ing / the fact that...",
                "normal": "Despite it was raining... (❌) | Although the rain... (❌)",
                "transformed": "Despite the rain / Despite being tired... (✅) | Although it was raining... (✅)",
                "note": "Никогда не ставьте «of» после Despite! Только Despite + Noun, либо In spite OF + Noun."
            },
            {
                "title": "Прямое противопоставление: Whereas / While vs However / Nevertheless",
                "pattern": "Clause A, whereas Clause B (в одном предложении)  |  Sentence A. However, Sentence B.",
                "normal": "Method A is fast, however it is less accurate. (❌ запятая-ошибка!)",
                "transformed": "Method A is fast; however, it is less accurate. / Method A is fast, whereas Method B is accurate. (✅)",
                "note": "However и Nevertheless — это наречия (не союзы!): перед ними нужна точка или точка с запятой (;), а после — запятая!"
            },
            {
                "title": "Причина и следствие: Because / Given that vs Due to / Consequently",
                "pattern": "Because / Given that + Clause  |  Due to / Owing to + Noun  |  Sentence A. Consequently, Sentence B.",
                "normal": "Due to the dataset was noisy... (❌)",
                "transformed": "Due to noisy data... / Given that the dataset was noisy... (✅)",
                "note": "«Albeit» (хотя и) — супер-элегантная связка C1 перед прилагательным или короткой фразой: a slow, albeit accurate, algorithm."
            }
        ],
        "examples": [
            {"en": "Despite having limited compute, the team achieved state-of-the-art results.", "highlight": "Despite having", "ru": "Несмотря на ограниченные вычислительные ресурсы, команда достигла передовых результатов.", "note": "После Despite ставим герундий (V-ing) или существительное.", "register": "Academic"},
            {"en": "CNNs excel at spatial features, whereas Transformers capture long-range dependencies.", "highlight": "whereas", "ru": "CNN отлично справляются с пространственными признаками, в то время как трансформеры улавливают дальние зависимости.", "note": "Whereas идеально сравнивает два объекта внутри одного предложения.", "register": "Academic"},
            {"en": "The model is computationally expensive; nevertheless, its accuracy justifies the cost.", "highlight": "; nevertheless,", "ru": "Модель дорога в вычислениях; тем не менее её точность оправдывает затраты.", "note": "Обратите внимание на пунктуацию: точка с запятой ДО и запятая ПОСЛЕ.", "register": "Academic / C1"},
            {"en": "The proof is concise, albeit slightly technical.", "highlight": "albeit", "ru": "Доказательство лаконичное, хотя и слегка техническое.", "note": "Albeit ставится прямо перед прилагательным/наречием без подлежащего и глагола.", "register": "C1 Style"},
            {"en": "In terms of interpretability, linear models still hold a clear advantage.", "highlight": "In terms of", "ru": "С точки зрения интерпретируемости линейные модели всё ещё имеют явное преимущество.", "note": "Прекрасный способ задать угол зрения в начале абзаца или ответа на интервью.", "register": "Work / Academic"}
        ],
        "common_mistakes": [
            {"wrong": "Despite of the high cost, we adopted the tool.", "right": "Despite the high cost (или In spite of the high cost), we adopted the tool.", "why": "Despite употребляется БЕЗ of."},
            {"wrong": "The model is fast, however it overfits easily.", "right": "The model is fast; however, it overfits easily. (или ...fast, but it overfits...)", "why": "Классическая ошибка «comma splice» в эссе: however нельзя просто ставить между двумя предложениями через запятую."},
            {"wrong": "Due to the server crashed, we lost the checkpoint.", "right": "Due to the server crash (или Because the server crashed), we lost the checkpoint.", "why": "После due to идёт существительное, а не целое предложение с глаголом."}
        ],
        "academic_tip": "По гайду **Harvard College Writing Center (Transitions)**, связки должны отражать реальную логику между абзацами, а не просто украшать текст. Выбирайте точный сигнал: контраст (`nevertheless`, `in contrast`), следствие (`consequently`, `thus`), уступка (`albeit`, `notwithstanding`), рамка (`in terms of`).",
        "concept_checks": [
            {
                "question": "Выберите грамматически безупречный вариант:",
                "options": ["Despite of the noise, the signal remained clear.", "Despite the noise, the signal remained clear.", "Despite it was noisy, the signal remained clear.", "Although the noise, the signal remained clear."],
                "correct_idx": 1,
                "explanation": "Despite + существительное (the noise), без предлога of."
            },
            {
                "question": "Где правильно расставлена пунктуация с «however»?",
                "options": ["The baseline is simple, however it performs well.", "The baseline is simple; however, it performs well.", "However the baseline is simple, it performs well.", "The baseline is simple however, it performs well."],
                "correct_idx": 1,
                "explanation": "Между двумя самостоятельными предложениями перед however ставится точка или точка с запятой (;), а после — запятая."
            },
            {
                "question": "Какая связка идеально встанет сюда: «The interface is minimalist, ___ intuitive.»?",
                "options": ["although", "despite", "albeit", "whereas"],
                "correct_idx": 2,
                "explanation": "Albeit («хотя и») специально используется перед одиночными прилагательными или короткими фразами без глагола."
            }
        ]
    },

    "en_b2_idioms": {
        "unit_number": 8,
        "part_title": "Часть II · Продвинутая грамматика (Oxford B2–C1)",
        "source_inspiration": "Oxford Word Skills (Advanced) & Cambridge English Idioms in Use",
        "reading_minutes": 4,
        "why_when": (
            "Носители английского в живой работе, стендапах, интервью и на семинарах редко говорят «придумать идею» как *invent an idea* — "
            "они скажут **come up with an idea**. Вместо «не могу полностью понять» — **I can't wrap my head around it**. "
            "Главное правило регистра: **фразовые глаголы и умеренные идиомы** отлично звучат в устной речи, Slack и интервью, но в строгих научных статьях заменяйте их на латинские эквиваленты (*rule out → eliminate*, *figure out → determine*)."
        ),
        "formulas": [
            {
                "title": "Разделяемые vs Неразделяемые фразовые глаголы",
                "pattern": "figure out [the bug] = figure [the bug] out  |  Местоимение ТОЛЬКО внутри: figure IT out!",
                "normal": "I need to figure out it. (❌)",
                "transformed": "I need to figure it out. (✅)",
                "note": "Если дополнение — местоимение (it, them, him), в разделяемых фразовых глаголах оно ВСЕГДА встаёт в середину!"
            },
            {
                "title": "Трёхсловные фразовые глаголы (всегда неразделяемые)",
                "pattern": "come up with + sth | keep up with + sth | get away with + sth",
                "normal": "come up an idea with (❌)",
                "transformed": "come up with a better solution (✅)",
                "note": "У трёхсловных фразовых глаголов объект всегда идёт в самом конце."
            }
        ],
        "examples": [
            {"en": "It took me a while to wrap my head around backpropagation.", "highlight": "wrap my head around", "ru": "Мне понадобилось время, чтобы до конца уложить в голове обратное распространение ошибки.", "note": "Очень естественная идиома для обсуждения сложных технических тем.", "register": "Spoken / Work"},
            {"en": "Let's not cut corners on data cleaning — it will cost us later.", "highlight": "cut corners", "ru": "Давай не будем халтурить / срезать углы на очистке данных — это аукнется позже.", "note": "Cut corners = делать наспех, жертвуя качеством.", "register": "Work / Engineering"},
            {"en": "We can rule out a hardware failure because the logs show a memory leak.", "highlight": "rule out", "ru": "Мы можем исключить аппаратный сбой, потому что логи показывают утечку памяти.", "note": "Rule out = исключить гипотезу/вариант (в статье: eliminate).", "register": "Tech / Spoken"},
            {"en": "That hypothesis didn't work, so we're back to the drawing board.", "highlight": "back to the drawing board", "ru": "Эта гипотеза не сработала, так что возвращаемся к чертежной доске (начинаем заново).", "note": "Образная и очень популярная рабочая идиома.", "register": "Work"},
            {"en": "You really hit the nail on the head with that observation.", "highlight": "hit the nail on the head", "ru": "Этим наблюдением ты попал точно в цель.", "note": "Похвала за точную формулировку проблемы.", "register": "Everyday / Work"}
        ],
        "common_mistakes": [
            {"wrong": "We need to figure out it before Friday.", "right": "We need to figure it out before Friday.", "why": "Местоимение «it» в разделяемых фразовых глаголах (figure out, narrow down, rule out) ставится ВНУТРЬ."},
            {"wrong": "In our thesis, we figured out a lot of cool stuff.", "right": "In our thesis, we identified several key factors.", "why": "Смешение регистров: в формальной научной работе фразовые глаголы и «stuff» лучше заменять на академические глаголы."}
        ],
        "academic_tip": "Разделяйте **2 регистра**: на командном созвоне, защите проекта устно или собеседовании говорите живо (`narrow down the options`, `come up with`, `wrap my head around`), а в тексте Bachelor's Thesis переключайтесь на формальные эквиваленты (`refine the candidate set`, `propose`, `comprehend`).",
        "concept_checks": [
            {
                "question": "Как правильно сказать с местоимением «it»?",
                "options": ["Let's rule out it.", "Let's rule it out.", "Let's out rule it.", "Let's it rule out."],
                "correct_idx": 1,
                "explanation": "Rule out — разделяемый фразовый глагол: с местоимением it единственный верный порядок — rule it out."
            },
            {
                "question": "Что означает «cut corners»?",
                "options": ["Найти элегантное математическое решение", "Сэкономить время/деньги в ущерб качеству (схалтурить)", "Завершить проект досрочно с премией", "Урезать бюджет отдела"],
                "correct_idx": 1,
                "explanation": "Cut corners — срезать углы, пропустить важные шаги ради скорости, ухудшив качество."
            },
            {
                "question": "Выберите правильное значение «narrow down»:",
                "options": ["Расширить список вариантов", "Сузить круг вариантов / гипотез", "Отложить задачу на потом", "Разобраться с багом"],
                "correct_idx": 1,
                "explanation": "Narrow down = постепенно исключить лишнее и сузить выбор до нескольких лучших вариантов."
            }
        ]
    },

    "jku_ai_ml": {
        "unit_number": 9,
        "part_title": "Часть III · Университетский трек JKU AI & Academic English",
        "source_inspiration": "JKU Linz AI Curriculum & MIT/Stanford Open Courseware Terminology",
        "reading_minutes": 5,
        "why_when": (
            "В англоязычном AI/ML недостаточно знать перевод отдельных слов — профессора, научные статьи и инженеры общаются **устойчивыми коллокациями**. "
            "Не «учить модель на новых данных», а **generalize to unseen data**; не «уменьшить переобучение», а **mitigate overfitting via regularization**. "
            "Эта глава собирает язык реальных лекций и статей по Machine Learning."
        ),
        "formulas": [
            {
                "title": "Жизненный цикл модели (точные глаголы)",
                "pattern": "preprocess data → train / fine-tune a model → evaluate on a held-out split → deploy for inference",
                "normal": "teach a neural network / check on new data (❌ калька)",
                "transformed": "train a neural network / evaluate generalization on unseen data (✅)",
                "note": "С моделью НЕ используют teach — только train, fit, fine-tune, optimize."
            },
            {
                "title": "Оптимизация и переобучение",
                "pattern": "minimize the loss function | backpropagate gradients | strike a trade-off between bias and variance",
                "normal": "make the error smaller by gradient descent",
                "transformed": "minimize the objective via stochastic gradient descent",
                "note": "Связка «trade-off between X and Y» — must-have для любых инженерных обсуждений и эссе!"
            }
        ],
        "examples": [
            {"en": "The model overfit the training set and fails to generalize to unseen data.", "highlight": "generalize to unseen data", "ru": "Модель переобучилась на обучающей выборке и не обобщает на новых данных.", "note": "Предлог всегда TO: generalize TO unseen data.", "register": "JKU / Paper"},
            {"en": "We apply dropout and weight decay to mitigate overfitting.", "highlight": "mitigate overfitting", "ru": "Мы применяем dropout и weight decay, чтобы ослабить переобучение.", "note": "Академический глагол mitigate («смягчить, снизить риск») звучит гораздо точнее, чем make less.", "register": "Paper"},
            {"en": "Self-attention enables Transformers to capture long-range dependencies in parallel.", "highlight": "capture long-range dependencies", "ru": "Механизм self-attention позволяет трансформерам улавливать дальние зависимости параллельно.", "note": "Capture dependencies — стандартная коллокация для описаний архитектур.", "register": "JKU / Paper"},
            {"en": "There is an inherent trade-off between model capacity and inference latency.", "highlight": "trade-off between ... and ...", "ru": "Существует неизбежный компромисс между ёмкостью модели и задержкой инференса.", "note": "Inherent trade-off = внутренне присущий компромисс.", "register": "Engineering / Paper"}
        ],
        "common_mistakes": [
            {"wrong": "We teached the model on the dataset.", "right": "We trained the model on the dataset.", "why": "Модели в ML всегда train / fit (а teach — только про людей)."},
            {"wrong": "The network generalizes well on new data.", "right": "The network generalizes well to unseen data.", "why": "Устойчивый предлог после generalize — TO."},
            {"wrong": "The accuracy became bigger by 3%.", "right": "Accuracy improved / increased by 3 percentage points.", "why": "В научных текстах метрики improve / increase / outperform, а не «become bigger»."}
        ],
        "academic_tip": "Когда описываете эксперимент на защите или в статье, всегда уточняйте **базовую линию (baseline)** и **разбиение данных (train / validation / test split)** — например: *«Our fine-tuned model outperforms the baseline by 4.2% on the held-out test set»*.",
        "concept_checks": [
            {
                "question": "Какая фраза звучит как настоящая статья с NeurIPS / лекции в JKU?",
                "options": ["The model teached well and generalizes on new data.", "The model trained well and generalizes to unseen data.", "The model studied well and works good on unseen data.", "The model did big accuracy on test."],
                "correct_idx": 1,
                "explanation": "Правильные коллокации: train a model + generalize TO unseen data."
            },
            {
                "question": "Выберите правильный предлог: «There is a fundamental trade-off ___ bias and variance.»",
                "options": ["among", "of", "between", "from"],
                "correct_idx": 2,
                "explanation": "Всегда: a trade-off BETWEEN A and B."
            },
            {
                "question": "Какой глагол лучше всего подходит к слову «overfitting» в академическом стиле?",
                "options": ["mitigate / prevent overfitting", "do smaller overfitting", "break overfitting", "cancel overfitting"],
                "correct_idx": 0,
                "explanation": "Mitigate (смягчить/снизить) и prevent (предотвратить) — стандартные академические глаголы."
            }
        ]
    },

    "jku_math": {
        "unit_number": 10,
        "part_title": "Часть III · Университетский трек JKU AI & Academic English",
        "source_inspiration": "JKU Mathematics for AI & Oxford Mathematical Writing Style",
        "reading_minutes": 5,
        "why_when": (
            "На лекциях по Linear Algebra, Calculus и Discrete Math в JKU нужно свободно читать формулы вслух и формулировать доказательства. "
            "Самые частые пробелы — как сказать «продифференцировать **по** x» (`differentiate with respect to x`), «без ограничения общности» (`without loss of generality`), "
            "«тогда и только тогда» (`if and only if`) и «от противного» (`by contradiction`)."
        ),
        "formulas": [
            {
                "title": "Математический анализ (Calculus)",
                "pattern": "differentiate f(x) WITH RESPECT TO x  |  by the chain rule  |  converge TO a global minimum",
                "normal": "take derivative by x (❌ калька с русского «по x»)",
                "transformed": "compute the partial derivative with respect to x (✅)",
                "note": "«По переменной x» в математике ВСЕГДА переводится как «with respect to x» (w.r.t. x)!"
            },
            {
                "title": "Линейная алгебра и доказательства",
                "pattern": "linearly independent | orthogonal to | positive semi-definite | proof by induction / contradiction",
                "normal": "prove from opposite (❌)",
                "transformed": "prove by contradiction / without loss of generality (✅)",
                "note": "«If and only if» сокращается в формулах как iff (необходимое и достаточное условие)."
            }
        ],
        "examples": [
            {"en": "We compute the partial derivative of the loss with respect to each weight.", "highlight": "with respect to", "ru": "Мы вычисляем частную производную функции потерь по каждому весу.", "note": "Ключевая связка для Calculus и Backpropagation.", "register": "Math / AI"},
            {"en": "Since the objective function is strictly convex, any local minimum is also a global minimum.", "highlight": "strictly convex ... global minimum", "ru": "Поскольку целевая функция строго выпукла, любой локальный минимум является и глобальным.", "note": "Convex = выпуклая, concave = вогнутая.", "register": "Math / Optimization"},
            {"en": "Without loss of generality, assume that the vectors are normalized to unit length.", "highlight": "Without loss of generality", "ru": "Без ограничения общности предположим, что векторы нормированы до единичной длины.", "note": "Стандартная фраза в начале математических доказательств (WLOG).", "register": "Proofs"},
            {"en": "A square matrix is invertible if and only if its determinant is non-zero.", "highlight": "invertible if and only if", "ru": "Квадратная матрица обратима тогда и только тогда, когда её определитель не равен нулю.", "note": "Invertible (или non-singular) = обратимая; singular = вырожденная.", "register": "Linear Algebra"}
        ],
        "common_mistakes": [
            {"wrong": "Differentiate the function by x.", "right": "Differentiate the function with respect to x.", "why": "Русское «по x» никогда не переводится как «by x» — только «with respect to x»."},
            {"wrong": "Let's prove it from the opposite.", "right": "Let's prove it by contradiction.", "why": "«Доказательство от противного» = proof by contradiction."},
            {"wrong": "The sequence converges in a limit.", "right": "The sequence converges to a limit.", "why": "Converge всегда требует предлога TO."}
        ],
        "academic_tip": "В математических текстах принято писать от первого лица множественного числа **«we»** («We now show that…», «Suppose for the sake of contradiction that…») — это так называемое «авторское we», вовлекающее читателя в ход доказательства.",
        "concept_checks": [
            {
                "question": "Как правильно сказать «частная производная по θ»?",
                "options": ["partial derivative by θ", "partial derivative on θ", "partial derivative with respect to θ", "partial derivative for θ"],
                "correct_idx": 2,
                "explanation": "В англоязычной математике всегда используется «with respect to» (сокращённо w.r.t.)."
            },
            {
                "question": "Как называется «доказательство от противного»?",
                "options": ["proof from opposite", "proof by contradiction", "proof against logic", "proof by negation"],
                "correct_idx": 1,
                "explanation": "Proof by contradiction (а по индукции — proof by induction)."
            },
            {
                "question": "Что означает аббревиатура «WLOG» в учебниках и на лекциях?",
                "options": ["With Logarithm of Gradient", "Without Loss of Generality", "Weighted Linear Orthogonal Grid", "Weak Limit of Growth"],
                "correct_idx": 1,
                "explanation": "WLOG = Without Loss of Generality («без ограничения общности»)."
            }
        ]
    },

    "jku_stats": {
        "unit_number": 11,
        "part_title": "Часть III · Университетский трек JKU AI & Academic English",
        "source_inspiration": "Harvard Stat 110 (Joe Blitzstein) & JKU Probability & Statistics",
        "reading_minutes": 5,
        "why_when": (
            "Теория вероятностей и статистика — фундамент байесовского ML и оценки экспериментов. "
            "В англоязычных курсах (как знаменитый **Harvard Stat 110**) критически важна точность формулировок: например, "
            "в проверке гипотез статистик никогда не говорит «мы *доказали* нулевую гипотезу» — правильно говорить **fail to reject the null hypothesis**!"
        ),
        "formulas": [
            {
                "title": "Условная вероятность и Байес",
                "pattern": "P(A | B) = probability of A GIVEN B  |  posterior ∝ likelihood × prior",
                "normal": "probability of A under condition B (❌ тяжело)",
                "transformed": "the probability of A conditioned on / given B (✅)",
                "note": "Символ «|» в формулах читается вслух просто как «given»!"
            },
            {
                "title": "Проверка гипотез (строгие формулировки)",
                "pattern": "reject the null hypothesis (p < α)  |  fail to reject the null hypothesis (p ≥ α)",
                "normal": "accept / prove the null hypothesis (❌ статистическая ошибка!)",
                "transformed": "fail to reject the null hypothesis at the 5% significance level (✅)",
                "note": "И знаменитое правило: Correlation does NOT imply causation!"
            }
        ],
        "examples": [
            {"en": "Assume that the samples are independent and identically distributed (i.i.d.).", "highlight": "independent and identically distributed", "ru": "Предположим, что наблюдения независимы и одинаково распределены (i.i.d.).", "note": "Базовое допущение почти всех алгоритмов ML.", "register": "Statistics / ML"},
            {"en": "Remember that strong correlation does not imply causation.", "highlight": "imply causation", "ru": "Помните, что сильная корреляция не подразумевает причинно-следственной связи.", "note": "Классика статистики: imply = подразумевать / влечь за собой.", "register": "Academic"},
            {"en": "We update the prior distribution using Bayes' theorem to obtain the posterior.", "highlight": "prior ... posterior", "ru": "Мы обновляем априорное распределение по теореме Байеса, чтобы получить апостериорное.", "note": "Prior = до данных, Posterior = после наблюдения данных.", "register": "Bayesian ML"},
            {"en": "Because the p-value is below 0.05, we reject the null hypothesis.", "highlight": "reject the null hypothesis", "ru": "Поскольку p-значение меньше 0.05, мы отвергаем нулевую гипотезу.", "note": "Statistically significant difference = статистически значимая разница.", "register": "Research"}
        ],
        "common_mistakes": [
            {"wrong": "We proved that the null hypothesis is true.", "right": "We failed to reject the null hypothesis.", "why": "В статистике отсутствие доказательств против H₀ не доказывает её истинность — только «fail to reject»."},
            {"wrong": "The dispersion of the distribution is high.", "right": "The variance of the distribution is high.", "why": "Русское «дисперсия» в статистике переводится как **variance** (а не dispersion!)."}
        ],
        "academic_tip": "Вдохновляясь курсом **Harvard Stat 110**, всегда различайте **random variable** (случайная величина, заглавная буква X) и её **realization / observed value** (конкретное значение x), а при описании ошибок указывайте **confidence interval** (доверительный интервал) или **standard deviation**.",
        "concept_checks": [
            {
                "question": "Как правильно перевести математический термин «дисперсия»?",
                "options": ["dispersion", "variance", "deviation", "covariance"],
                "correct_idx": 1,
                "explanation": "Дисперсия = variance (Var(X)), а стандартное отклонение = standard deviation."
            },
            {
                "question": "Как вслух читается запись P(A | B)?",
                "options": ["probability of A divided by B", "probability of A given B", "probability of A minus B", "probability of A if B"],
                "correct_idx": 1,
                "explanation": "Вертикальная черта «|» в теории вероятностей читается как «given» (при условии)."
            },
            {
                "question": "Если p-value = 0.24 (больше 0.05), какой вывод корректен?",
                "options": ["We accept and prove the null hypothesis.", "We reject the null hypothesis.", "We fail to reject the null hypothesis.", "The result is statistically significant."],
                "correct_idx": 2,
                "explanation": "При p ≥ 0.05 мы не отвергаем нулевую гипотезу: «fail to reject the null hypothesis»."
            }
        ]
    },

    "jku_algo_ds": {
        "unit_number": 12,
        "part_title": "Часть III · Университетский трек JKU AI & Academic English",
        "source_inspiration": "CLRS (Introduction to Algorithms) & JKU Algorithms & Data Structures",
        "reading_minutes": 4,
        "why_when": (
            "Эта лексика нужна дважды: сначала на экзаменах по **Algorithms & Data Structures в JKU**, а затем — на **каждом техническом собеседовании в IT и AI-компаниях**! "
            "Важно уметь чётко объяснять сложность (`runs in O(n log n) worst-case time`), структуры данных и компромиссы по памяти (`space-time trade-off`)."
        ),
        "formulas": [
            {
                "title": "Описание сложности алгоритма (Big-O)",
                "pattern": "runs in O(...) worst-case / amortized time | requires O(...) auxiliary space",
                "normal": "The algorithm works for O(n log n) time. (❌)",
                "transformed": "The algorithm runs in O(n log n) worst-case time. (✅)",
                "note": "С временем работы всегда предлог IN: runs IN linear / logarithmic / quadratic time."
            },
            {
                "title": "Обход графов и динамическое программирование",
                "pattern": "traverse a graph using BFS / DFS | break down into overlapping subproblems | cache results (memoization)",
                "normal": "walk through the graph / remember old answers",
                "transformed": "traverse the graph / memoize overlapping subproblems",
                "note": "Обратите внимание: memoization (без «r» — от memo, «заметка»), а не memorization!"
            }
        ],
        "examples": [
            {"en": "Merge sort runs in O(n log n) worst-case time and uses O(n) auxiliary space.", "highlight": "runs in O(n log n) worst-case time", "ru": "Сортировка слиянием работает за O(n log n) в худшем случае и требует O(n) дополнительной памяти.", "note": "Идеальный шаблон ответа на техническом интервью!", "register": "Tech / Interview"},
            {"en": "Hash tables provide O(1) average-case lookup, provided that collisions are handled properly.", "highlight": "average-case lookup", "ru": "Хеш-таблицы обеспечивают поиск за O(1) в среднем при условии правильной обработки коллизий.", "note": "Lookup = поиск по ключу; chaining / open addressing = способы решения коллизий.", "register": "CS / Interview"},
            {"en": "Dynamic programming avoids redundant computation by caching overlapping subproblems.", "highlight": "overlapping subproblems", "ru": "Динамическое программирование избегает лишних вычислений за счёт кэширования перекрывающихся подзадач.", "note": "Ключевой признак задач на DP: overlapping subproblems + optimal substructure.", "register": "CS / Exam"},
            {"en": "We represent the sparse graph as an adjacency list rather than an adjacency matrix.", "highlight": "adjacency list", "ru": "Мы представляем разреженный граф в виде списка смежности, а не матрицы смежности.", "note": "Sparse graph = разреженный граф, dense graph = плотный граф.", "register": "CS / JKU"}
        ],
        "common_mistakes": [
            {"wrong": "Binary search works for O(log n) time.", "right": "Binary search runs in O(log n) time.", "why": "Правильная коллокация: run IN O(...) time."},
            {"wrong": "We use memorization in dynamic programming.", "right": "We use memoization in dynamic programming.", "why": "В CS термин пишется без «r» — memoization (кэширование результатов вызовов)."}
        ],
        "academic_tip": "На технических интервью проговаривайте мысли структурировано: *«A naive brute-force approach takes O(n²) time. However, we can optimize this to O(n) time at the cost of O(n) extra space by using a hash map.»*",
        "concept_checks": [
            {
                "question": "Выберите правильный предлог: «This sorting algorithm runs ___ O(n log n) time.»",
                "options": ["for", "at", "in", "by"],
                "correct_idx": 2,
                "explanation": "Стандартная формула в CS: run IN O(...) time."
            },
            {
                "question": "Как называется «список смежности» для хранения разреженного графа?",
                "options": ["neighbor array", "adjacency list", "connection queue", "edge table"],
                "correct_idx": 1,
                "explanation": "Adjacency list (список смежности) vs adjacency matrix (матрица смежности)."
            },
            {
                "question": "Какой термин описывает кэширование результатов подзадач в DP?",
                "options": ["memorization", "memoization", "minimization", "materialization"],
                "correct_idx": 1,
                "explanation": "Memoization (от слова memo) — кэширование вычисленных значений подзадач."
            }
        ]
    },

    "jku_academic": {
        "unit_number": 13,
        "part_title": "Часть III · Университетский трек JKU AI & Academic English",
        "source_inspiration": "Oxford Academic Phrasebank (Manchester) & Harvard Writing Center",
        "reading_minutes": 5,
        "why_when": (
            "Учёба в европейском университете — это не только формулы, но и **академическая культура общения**: как вежливо задать вопрос профессору на Office Hours, "
            "как корректно раскритиковать статью на семинаре (без грубого *«This paper is bad»*), и как использовать **хеджирование (Hedging)** — "
            "осторожный научный язык (*suggests, indicates, appears to*), чтобы ваши утверждения в Bachelor's Thesis нельзя было легко опровергнуть."
        ),
        "formulas": [
            {
                "title": "Вежливые вопросы на лекции и Office Hours",
                "pattern": "Could you clarify the intuition behind…? | Does this assumption still hold when…?",
                "normal": "I don't understand step 3, explain again! (❌ слишком резко)",
                "transformed": "Could you walk me through step 3 of the derivation? I got stuck on the transition. (✅)",
                "note": "Использование Could you… / Would it be accurate to say that… сразу звучит профессионально и уважительно."
            },
            {
                "title": "Хеджирование (Academic Hedging — стандарт Oxford & Harvard)",
                "pattern": "Categorical (❌): X proves Y  →  Hedged (✅): Our findings suggest / indicate that X may contribute to Y",
                "normal": "This proves our model is the best forever. (❌)",
                "transformed": "Our empirical results suggest that the proposed model outperforms the baseline under these conditions. (✅)",
                "note": "Хороший исследователь всегда обозначает границы применимости (limitations) и избегает голословных абсолютов."
            }
        ],
        "examples": [
            {"en": "Could you clarify the intuition behind this regularization term?", "highlight": "clarify the intuition behind", "ru": "Не могли бы вы пояснить интуитивный смысл этого члена регуляризации?", "note": "Любимая и очень естественная формулировка студентов на лекциях по AI.", "register": "Office Hours"},
            {"en": "A key limitation of this study is its reliance on synthetic benchmarks.", "highlight": "A key limitation of this study is", "ru": "Ключевым ограничением данного исследования является опора на синтетические бенчмарки.", "note": "Дипломатичная и точная академическая критика статьи.", "register": "Paper / Seminar"},
            {"en": "To ensure reproducibility, we fixed the random seed and averaged results across five runs.", "highlight": "To ensure reproducibility", "ru": "Чтобы обеспечить воспроизводимость, мы зафиксировали random seed и усреднили результаты по пяти запускам.", "note": "Обязательная фраза для раздела Experiments вашей дипломной работы!", "register": "Bachelor's Thesis"},
            {"en": "Our findings broadly align with prior work in representation learning.", "highlight": "align with prior work", "ru": "Наши результаты в целом согласуются с предыдущими работами в области representation learning.", "note": "Align with = согласовываться с; prior work = предшествующие исследования.", "register": "Paper"}
        ],
        "common_mistakes": [
            {"wrong": "The authors' method is totally wrong because it is slow.", "right": "A notable drawback of the proposed method is its computational overhead.", "why": "В академической культуре критикуют конкретные ограничения (drawback, limitation, overhead), а не вешают ярлык «wrong/bad»."},
            {"wrong": "In my opinion, the results prove 100% that dropout works.", "right": "The empirical evidence suggests that dropout consistently improves generalization.", "why": "Избегайте «In my opinion» и категоричного «prove 100%» в научных текстах."}
        ],
        "academic_tip": "Когда пишете эссе или Bachelor's Thesis, сразу после чтения этой главы перейдите в раздел **«Эссе и Thesis B2–C1»** в боковом меню — там встроен Academic Phrasebank, чтобы тренировать эти конструкции на живых текстах с проверкой по 4 критериям!",
        "concept_checks": [
            {
                "question": "Какая фраза лучше всего подходит для научной статьи (принцип Academic Hedging)?",
                "options": ["Our experiment proves 100% that this architecture is unbeatable.", "In my personal opinion, this model is super good.", "Our empirical findings suggest that this architecture outperforms the baseline.", "Everyone knows this model is way better."],
                "correct_idx": 2,
                "explanation": "Empirical findings suggest + outperforms the baseline — эталонный академический стиль Oxford/Harvard."
            },
            {
                "question": "Как вежливо и грамотно спросить профессора, сохраняется ли теорема в другом случае?",
                "options": ["Does this assumption still hold when the data is non-linear?", "Is this thing still working if data is weird?", "Why doesn't it work for non-linear?", "Tell me if this assumption is ok."],
                "correct_idx": 0,
                "explanation": "«Does this assumption hold when…?» — точная академическая коллокация (assumption holds = допущение выполняется)."
            },
            {
                "question": "Что означает фраза «align with prior work»?",
                "options": ["Противоречить предыдущим статьям", "Согласовываться с предыдущими исследованиями", "Копировать чужой код", "Заменить старые статьи"],
                "correct_idx": 1,
                "explanation": "Align with prior work = совпадать по выводам / согласовываться с ранее опубликованными работами."
            }
        ]
    },

    "de_a1_start": {
        "unit_number": 1,
        "part_title": "Teil I · Основы немецкого для жизни в Австрии (A1)",
        "source_inspiration": "Menschen / Schritte International & Österreichisches Deutsch",
        "reading_minutes": 4,
        "why_when": (
            "В немецком языке есть два золотых правила с первого дня: **глагол в обычном утверждении всегда стоит ровно на 2-м месте** (V2-Regel), "
            "а **каждое существительное учится сразу с артиклем (`der / die / das`)** и пишется с заглавной буквы."
        ),
        "formulas": [
            {
                "title": "Правило второго места глагола (V2-Regel)",
                "pattern": "[Позиция 1: Подлежащее или Время] + [Позиция 2: ГЛАГОЛ] + всё остальное",
                "normal": "Heute ich studiere in Linz. (❌)",
                "transformed": "Heute studiere ich in Linz. (✅)",
                "note": "Как только на 1-е место выходит время (Heute) или место (In Linz), подлежащее (ich) уходит ПОСЛЕ глагола!"
            }
        ],
        "examples": [
            {"en": "Ich studiere Künstliche Intelligenz an der JKU in Linz.", "highlight": "studiere", "ru": "Я изучаю искусственный интеллект в JKU в Линце.", "note": "Глагол studiere ровно на 2-м месте.", "register": "Alltag / Uni"},
            {"en": "Heute habe ich zwei Vorlesungen.", "highlight": "Heute habe ich", "ru": "Сегодня у меня две лекции.", "note": "Heute заняло 1-е место → глагол habe на 2-м → ich на 3-м!", "register": "Uni"},
            {"en": "Könnten Sie das bitte wiederholen?", "highlight": "Könnten Sie", "ru": "Не могли бы Вы, пожалуйста, это повторить?", "note": "Вежливая форма Sie всегда пишется с большой буквы.", "register": "Höflich"}
        ],
        "common_mistakes": [
            {"wrong": "Morgen ich gehe in die Bibliothek.", "right": "Morgen gehe ich in die Bibliothek.", "why": "Нарушено правило V2: глагол gehe должен быть на 2-м месте сразу после Morgen."}
        ],
        "academic_tip": "В Австрии вместо «Hallo / Tschüss» часто услышите дружелюбное **Servus** (на «ты») и вежливое **Grüß Gott / Auf Wiederschauen** (на «Вы»). Пригодится в Линце каждый день!",
        "concept_checks": [
            {
                "question": "Выберите правильный порядок слов (V2-Regel):",
                "options": ["Heute ich lerne Deutsch.", "Heute lerne ich Deutsch.", "Ich heute lerne Deutsch.", "Lerne ich heute Deutsch."],
                "correct_idx": 1,
                "explanation": "В утверждении спрягаемый глагол (lerne) всегда стоит строго на 2-й позиции."
            }
        ]
    }
}


# ---- Merge the 9 newly added Oxford / Harvard Units & apply clean sequential Unit 1..22 numbering ----
from backend.seed_data.textbook_chapters_expanded import EXPANDED_TEXTBOOK_CHAPTERS

TEXTBOOK_CHAPTERS.update(EXPANDED_TEXTBOOK_CHAPTERS)

_UNIT_ORDER_OVERRIDES = {
    # Part I: Foundation, A2 Expansion, Tenses, Modals & B1 Idiom Bridge (Units 1-9)
    "en_a1_foundations": (1, "Часть I · База, Времена и Модальные (A1–B1)"),
    "en_a2_past_future": (2, "Часть I · База, Времена и Модальные (A1–B1)"),
    "en_a2_comparison_quantifiers": (3, "Часть I · База, Времена и Модальные (A1–B1)"),
    "en_a2_everyday_situations": (4, "Часть I · База, Времена и Модальные (A1–B1)"),
    "en_b1_perfect_vs_past": (5, "Часть I · База, Времена и Модальные (A1–B1)"),
    "en_b1_continuous_narrative": (6, "Часть I · База, Времена и Модальные (A1–B1)"),
    "en_b1_modals": (7, "Часть I · База, Времена и Модальные (A1–B1)"),
    "en_b1_articles_preps": (8, "Часть I · База, Времена и Модальные (A1–B1)"),
    "en_b1_idioms_bridge": (9, "Часть I · База, Времена и Модальные (A1–B1)"),
    # Part II: Upper-Intermediate Grammar B2 & B2 Idiom Bridge (Units 10-15)
    "en_b2_passive_causative": (10, "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)"),
    "en_b2_gerund_infinitive": (11, "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)"),
    "en_b2_relative_participle": (12, "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)"),
    "en_b2_conditionals": (13, "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)"),
    "en_b2_connectors": (14, "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)"),
    "en_b2_idioms": (15, "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)"),
    # Part III: Advanced C1 Mastery & C1 Idiom Bridge (Units 16-19)
    "en_c1_inversion": (16, "Часть III · Мастерство C1 (Oxford Advanced & Harvard Style)"),
    "en_c1_cleft_emphasis": (17, "Часть III · Мастерство C1 (Oxford Advanced & Harvard Style)"),
    "en_c1_reported_hedging": (18, "Часть III · Мастерство C1 (Oxford Advanced & Harvard Style)"),
    "en_c1_idioms_collocations": (19, "Часть III · Мастерство C1 (Oxford Advanced & Harvard Style)"),
    # Part IV: JKU Linz AI & Academic English (Units 20-24)
    "jku_ai_ml": (20, "Часть IV · Университетский трек JKU AI & Academic English"),
    "jku_math": (21, "Часть IV · Университетский трек JKU AI & Academic English"),
    "jku_stats": (22, "Часть IV · Университетский трек JKU AI & Academic English"),
    "jku_algo_ds": (23, "Часть IV · Университетский трек JKU AI & Academic English"),
    "jku_academic": (24, "Часть IV · Университетский трек JKU AI & Academic English"),
    # Part V: Advanced Everyday, Study & Career Vocabulary (Units 25-28)
    "en_lex_everyday_b2c1": (25, "Часть V · Продвинутая лексика для жизни, учёбы и карьеры (B2–C1)"),
    "en_lex_career_it": (26, "Часть V · Продвинутая лексика для жизни, учёбы и карьеры (B2–C1)"),
    "en_lex_debate_c1": (27, "Часть V · Продвинутая лексика для жизни, учёбы и карьеры (B2–C1)"),
    "en_lex_study_life": (28, "Часть V · Продвинутая лексика для жизни, учёбы и карьеры (B2–C1)"),
    # Part VI: C2 Proficiency Mastery (Units 29-32)
    "en_c2_ellipsis_fronting": (29, "Часть VI · Мастерство C2 (Cambridge Proficiency CPE)"),
    "en_c2_inversion_participles": (30, "Часть VI · Мастерство C2 (Cambridge Proficiency CPE)"),
    "en_c2_nuance_modality": (31, "Часть VI · Мастерство C2 (Cambridge Proficiency CPE)"),
    "en_c2_idioms_rhetoric": (32, "Часть VI · Мастерство C2 (Cambridge Proficiency CPE)"),
}

from backend.seed_data.en_a2_expanded import A2_EXTRA_CHAPTERS
from backend.seed_data.en_lexical_units import LEXICAL_CHAPTERS
from backend.seed_data.en_c2_units import C2_CHAPTERS
from backend.seed_data.textbook_writing import TEXTBOOK_WRITING_TASKS, WRITING_LADDER_TIERS
from backend.seed_data.textbook_reading import TEXTBOOK_READING
from backend.seed_data.textbook_listening import TEXTBOOK_LISTENING
from backend.seed_data.en_unit_vocab import build_unit_vocab_terms

TEXTBOOK_CHAPTERS.update(A2_EXTRA_CHAPTERS)
TEXTBOOK_CHAPTERS.update(LEXICAL_CHAPTERS)
TEXTBOOK_CHAPTERS.update(C2_CHAPTERS)

for _tid, (_unum, _ptitle) in _UNIT_ORDER_OVERRIDES.items():
    if _tid in TEXTBOOK_CHAPTERS:
        TEXTBOOK_CHAPTERS[_tid]["unit_number"] = _unum
        TEXTBOOK_CHAPTERS[_tid]["part_title"] = _ptitle

for _tid, _wtask in TEXTBOOK_WRITING_TASKS.items():
    if _tid in TEXTBOOK_CHAPTERS and "writing_task" not in TEXTBOOK_CHAPTERS[_tid]:
        TEXTBOOK_CHAPTERS[_tid]["writing_task"] = _wtask

for _tid, _rtask in TEXTBOOK_READING.items():
    if _tid in TEXTBOOK_CHAPTERS:
        TEXTBOOK_CHAPTERS[_tid]["reading"] = _rtask

for _tid, _ltask in TEXTBOOK_LISTENING.items():
    if _tid in TEXTBOOK_CHAPTERS:
        TEXTBOOK_CHAPTERS[_tid]["listening"] = _ltask

for _tid, _vterms in build_unit_vocab_terms().items():
    if _tid in TEXTBOOK_CHAPTERS and "vocab_terms" not in TEXTBOOK_CHAPTERS[_tid]:
        TEXTBOOK_CHAPTERS[_tid]["vocab_terms"] = _vterms
