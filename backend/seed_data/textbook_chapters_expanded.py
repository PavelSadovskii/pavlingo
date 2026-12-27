"""
Full Oxford / Cambridge / Harvard Textbook Chapters for the 9 newly added Units
(Units 4, 5, 7, 8, 9, 10, 15, 16, 17) — merged into TEXTBOOK_CHAPTERS.
"""

EXPANDED_TEXTBOOK_CHAPTERS = {
    "en_b1_continuous_narrative": {
        "unit_number": 4,
        "part_title": "Часть I · База, Времена и Модальные (A1–B1)",
        "source_inspiration": "Oxford English Grammar Course (Intermediate) & Cambridge Grammar in Use",
        "reading_minutes": 5,
        "why_when": (
            "Простые времена (Simple) передают сухие факты, а **времена группы Continuous и Past Perfect** оживляют речь: они показывают "
            "**процесс в развитии**, **фон истории** (что происходило, когда случилось событие), **длительность до настоящего момента** "
            "и **предпрошедшее действие** (что случилось раньше другого события в прошлом). Также критически важно знать **глаголы состояния (Stative Verbs)**, которые НЕ употребляются с `-ing`."
        ),
        "formulas": [
            {
                "title": "1. Фон + прерывающее событие (Past Continuous + Past Simple)",
                "pattern": "was / were + V-ing  +  when  +  Past Simple (V2)",
                "normal": "Я дебажил скрипт (длительный фон) → свет погас (резкое событие).",
                "transformed": "I was debugging the script when the power went out.",
                "note": "Два параллельных фона соединяются через While: While the model was training, I was writing notes."
            },
            {
                "title": "2. Present Perfect Continuous (длительность до сейчас)",
                "pattern": "have / has + been + V-ing  +  for / since",
                "normal": "I study English for 3 hours now. (❌)",
                "transformed": "I have been studying English for three hours straight. (✅)",
                "note": "Если важен сам ПРОЦЕСС и усталость/длительность (How long...?) → Perfect Continuous. Если важен КОЛИЧЕСТВЕННЫЙ результат («прочитал 3 статьи») → Present Perfect Simple."
            },
            {
                "title": "3. Past Perfect (событие ДО другого события в прошлом)",
                "pattern": "By the time / Before + V2,  Subject + had + V3",
                "normal": "Мы пришли на лекцию (2-е событие). Лекция началась раньше (1-е событие).",
                "transformed": "By the time we arrived, the lecture had already started.",
                "note": "Past Perfect = «прошлое до прошлого». Без второй точки в прошлом он почти не используется."
            },
            {
                "title": "4. Глаголы состояния (Stative Verbs — без -ing!)",
                "pattern": "know, understand, believe, realize, own, belong, prefer, seem, consist of",
                "normal": "I am understanding this theorem now! (❌)",
                "transformed": "I understand this theorem now! (✅)",
                "note": "Даже если стоит слово «now», глаголы состояния остаются в Simple."
            }
        ],
        "examples": [
            {"en": "I was reviewing the lecture notes when my roommate called.", "highlight": "was reviewing ... called", "ru": "Я просматривал конспект лекции, когда позвонил сосед.", "note": "Классическая связка фона (Past Continuous) и короткого действия (Past Simple).", "register": "Everyday"},
            {"en": "How long have you been working on this research project?", "highlight": "have you been working", "ru": "Как долго ты уже работаешь над этим исследовательским проектом?", "note": "Вопрос про длительность процесса до сих пор — Present Perfect Continuous.", "register": "University"},
            {"en": "By the time the patch was deployed, thousands of users had already seen the error.", "highlight": "had already seen", "ru": "К моменту выката патча тысячи пользователей уже увидели ошибку.", "note": "Past Perfect чётко выстраивает хронологию событий.", "register": "Tech / Narrative"},
            {"en": "He is constantly interrupting me during team discussions!", "highlight": "is constantly interrupting", "ru": "Он постоянно перебивает меня во время командных обсуждений!", "note": "Continuous + always/constantly передаёт эмоциональное раздражение.", "register": "Spoken / B2"},
            {"en": "Now I finally understand how gradient clipping works.", "highlight": "understand", "ru": "Теперь я наконец понимаю, как работает обрезка градиентов.", "note": "Understand — stative verb, поэтому НЕ «am understanding».", "register": "University"}
        ],
        "common_mistakes": [
            {"wrong": "I am knowing him since 2022.", "right": "I have known him since 2022.", "why": "Know — глагол состояния (без -ing), а «since 2022» требует Present Perfect."},
            {"wrong": "When we arrived, the train already left.", "right": "When we arrived, the train had already left.", "why": "Поезд ушёл ДО нашего приезда — нужен Past Perfect (had left)."},
            {"wrong": "How long are you living in Linz?", "right": "How long have you been living in Linz?", "why": "«Как долго уже (до сих пор)?» никогда не переводится через Present Continuous."}
        ],
        "academic_tip": "На собеседованиях в IT/AI (поведенческие вопросы STAR: *Tell me about a difficult bug you solved*) связка **Past Continuous + Past Simple + Past Perfect** делает ваш рассказ кристально структурированным и живым.",
        "concept_checks": [
            {
                "question": "Выберите правильное предложение:",
                "options": ["I am understanding your point now.", "I understand your point now.", "I have been understanding your point now.", "I was understand your point now."],
                "correct_idx": 1,
                "explanation": "Understand — глагол состояния (stative verb), он не употребляется в Continuous."
            },
            {
                "question": "«К тому моменту как мы открыли логи, скрипт уже упал». Выберите верный вариант:",
                "options": ["By the time we opened the logs, the script already crashed.", "By the time we opened the logs, the script had already crashed.", "By the time we had opened the logs, the script crashed.", "By the time we were opening the logs, the script was crashing."],
                "correct_idx": 1,
                "explanation": "Падение произошло РАНЬШЕ открытия логов → had already crashed (Past Perfect)."
            },
            {
                "question": "Как правильно спросить: «Как долго ты уже учишь Python?»",
                "options": ["How long are you learning Python?", "How long do you learn Python?", "How long have you been learning Python?", "How long did you learn Python?"],
                "correct_idx": 2,
                "explanation": "Действие началось в прошлом и продолжается до настоящего момента → Present Perfect Continuous."
            }
        ]
    },

    "en_b1_modals": {
        "unit_number": 5,
        "part_title": "Часть I · База, Времена и Модальные (A1–B1)",
        "source_inspiration": "Oxford Practice Grammar (Intermediate–Advanced • G. Yule)",
        "reading_minutes": 5,
        "why_when": (
            "Модальные глаголы передают **отношение говорящего**: обязанность, отсутствие необходимости, запрет, вежливость и **степень уверенности (дедукцию)** — "
            "как о настоящем, так и о прошлом! В русском языке «должно быть» и «должен» выглядят похоже, а в английском **mustn't** и **don't have to** имеют вообще противоположный смысл."
        ),
        "formulas": [
            {
                "title": "1. Запрет vs Отсутствие необходимости (главная ловушка!)",
                "pattern": "mustn't = СТРОГО НЕЛЬЗЯ  |  don't have to / don't need to = НЕ ОБЯЗАТЕЛЬНО",
                "normal": "You mustn't come if you're busy. (❌ звучит как «Тебе запрещено приходить!»)",
                "transformed": "You don't have to come if you're busy. (✅ «Не обязательно приходить»)",
                "note": "В прошедшем времени для обязанности используется ТОЛЬКО had to (у must нет прошедшей формы!)."
            },
            {
                "title": "2. Дедукция о прошлом (Modal + have + V3)",
                "pattern": "must have + V3 (99% да) | might/could have + V3 (возможно) | can't have + V3 (99% нет!)",
                "normal": "He mustn't have done that! (❌ ошибка!)",
                "transformed": "He can't have done that! (✅ «Не может быть, чтобы он это сделал!»)",
                "note": "А «should have + V3» — это сожаление/упрёк: I should have checked the logs earlier (надо было проверить!)."
            },
            {
                "title": "3. Советы и вежливые просьбы",
                "pattern": "had better + V1 (без to!)  |  Could you possibly...?  |  Would you mind if I + V2?",
                "normal": "You had better to back up the data. (❌)",
                "transformed": "You'd better back up the data. (✅)",
                "note": "После модальных глаголов (и после had better) частица TO не ставится (исключение: ought to, have to)."
            }
        ],
        "examples": [
            {"en": "You don't have to memorize every formula; focus on the intuition.", "highlight": "don't have to", "ru": "Тебе не обязательно заучивать каждую формулу — сфокусируйся на интуиции.", "note": "Отсутствие необходимости → don't have to.", "register": "University"},
            {"en": "You mustn't commit private credentials to version control.", "highlight": "mustn't", "ru": "Ни в коем случае нельзя коммитить приватные ключи в систему контроля версий.", "note": "Жёсткий запрет → mustn't.", "register": "Tech / Security"},
            {"en": "The server must have crashed overnight because the training stopped at epoch 12.", "highlight": "must have crashed", "ru": "Сервер, должно быть, упал ночью, потому что обучение остановилось на 12-й эпохе.", "note": "Логический вывод о прошлом → must have + V3.", "register": "Tech"},
            {"en": "She can't have missed the deadline — she always submits early.", "highlight": "can't have missed", "ru": "Не может быть, чтобы она пропустила дедлайн — она всегда сдаёт заранее.", "note": "Невозможность в прошлом → can't have + V3 (НЕ mustn't have!).", "register": "Everyday / Work"},
            {"en": "We should have shuffled the dataset before splitting it.", "highlight": "should have shuffled", "ru": "Нам следовало перемешать датасет перед его разбиением.", "note": "Сожаление о прошлом действии → should have + V3.", "register": "Academic / Tech"}
        ],
        "common_mistakes": [
            {"wrong": "Yesterday I must stay at work until 9 PM.", "right": "Yesterday I had to stay at work until 9 PM.", "why": "В прошедшем времени вместо must всегда используется had to."},
            {"wrong": "He mustn't have written this code.", "right": "He can't have written this code.", "why": "Для отрицательной дедукции («не может быть, что…») используется can't have + V3."},
            {"wrong": "You should to read this chapter carefully.", "right": "You should read this chapter carefully.", "why": "После should, must, might, could, can никогда не ставится «to»."}
        ],
        "academic_tip": "В научных статьях модальные глаголы **may / might / could** — главный инструмент академической скромности (Hedging): вместо категоричного *«This causes bias»* пишите *«This may introduce sampling bias»*.",
        "concept_checks": [
            {
                "question": "Вход в университетскую библиотеку бесплатный. Как сказать правильно?",
                "options": ["You mustn't pay to enter.", "You don't have to pay to enter.", "You can't have paid to enter.", "You shouldn't to pay."],
                "correct_idx": 1,
                "explanation": "Платить НЕ обязательно (нет запрета, просто нет необходимости) → don't have to."
            },
            {
                "question": "Вы видите, что асфальт мокрый. Как выразить уверенную догадку о прошлом?",
                "options": ["It must rain last night.", "It must have rained last night.", "It should have rained last night.", "It had to rain last night."],
                "correct_idx": 1,
                "explanation": "Уверенный логический вывод о прошлом событии → must have + V3."
            },
            {
                "question": "Выберите правильный антоним к «He must have forgotten»:",
                "options": ["He mustn't have forgotten.", "He can't have forgotten.", "He don't have forgotten.", "He didn't must forget."],
                "correct_idx": 1,
                "explanation": "Отрицательная дедукция о прошлом всегда строится через can't have + V3."
            }
        ]
    },

    "en_b1_idioms_bridge": {
        "unit_number": 7,
        "part_title": "Часть I · База, Времена и Модальные (A1–B1)",
        "source_inspiration": "Oxford Word Skills (Intermediate) • Мост живой речи B1 → B2",
        "reading_minutes": 4,
        "why_when": (
            "Вы завершили всю базовую грамматику A1–B1! Перед переходом на сложную грамматику B2 сделаем **первый мост живой идиоматики**: "
            "именно эти 15 фразовых глаголов и идиом звучат у носителей в каждом втором разговоре на кампусе, в переписке и на работе. "
            "Их секрет — **грамматическое управление** (например, после `end up` и `put off` всегда идёт `V-ing`!)."
        ),
        "formulas": [
            {
                "title": "Фразовые глаголы с обязательным V-ing",
                "pattern": "end up + V-ing (в итоге сделать)  |  put off + V-ing (откладывать)",
                "normal": "We ended up to rewrite the code. (❌)",
                "transformed": "We ended up rewriting the code. / Don't put off studying! (✅)",
                "note": "После любого фразового глагола с предлогом/наречием следующий глагол почти всегда принимает форму -ing."
            },
            {
                "title": "Устойчивые связки для общения и работы",
                "pattern": "turn out (to be / that) | be on the same page | in the long run | get the hang of sth",
                "normal": "It became clear that it was easy.",
                "transformed": "It turned out to be a piece of cake!",
                "note": "Эти выражения полностью нейтральны — их смело можно использовать и с друзьями, и с коллегами."
            }
        ],
        "examples": [
            {"en": "We planned to use C++, but we ended up prototyping everything in Python.", "highlight": "ended up prototyping", "ru": "Мы планировали использовать C++, но в итоге сделали прототип на Python.", "note": "End up + V-ing описывает неожиданный итог.", "register": "Tech / Everyday"},
            {"en": "Before we split the tasks, let's make sure we're all on the same page.", "highlight": "on the same page", "ru": "Прежде чем делить задачи, давай убедимся, что мы все понимаем всё одинаково.", "note": "Любимая фраза тимлидов и командных проектов.", "register": "Work / Uni"},
            {"en": "Learning touch typing feels slow at first, but it pays off in the long run.", "highlight": "pays off in the long run", "ru": "Слепая печать сначала кажется медленной, но в долгосрочной перспективе окупается.", "note": "Естественная связка pay off + in the long run.", "register": "Everyday / Work"},
            {"en": "Linux seemed intimidating at first, yet I quickly got the hang of it.", "highlight": "got the hang of it", "ru": "Linux сначала пугал, но я быстро в нём освоился.", "note": "Get the hang of = набить руку, понять принцип.", "register": "Spoken"},
            {"en": "Don't put off catching up on the lectures — finals are closer than you think.", "highlight": "put off catching up on", "ru": "Не откладывай навёрстывание лекций — экзамены ближе, чем кажется.", "note": "Два суперполезных фразовых глагола в одной фразе!", "register": "University"}
        ],
        "common_mistakes": [
            {"wrong": "He ended up to move to Vienna.", "right": "He ended up moving to Vienna.", "why": "После end up всегда используется герундий (V-ing), а не инфинитив."},
            {"wrong": "We are on the same wave.", "right": "We are on the same page (или on the same wavelength).", "why": "Русская калька «на одной волне» по-английски звучит как on the same page / wavelength."}
        ],
        "academic_tip": "Добавляйте идиомы постепенно — не пытайтесь вставить пять штук в один абзац. 1–2 точных выражения (`in the long run`, `on the same page`, `turn out`) делают устную речь невероятно естественной!",
        "concept_checks": [
            {
                "question": "Выберите правильную форму глагола: «We ended up ___ two extra hours on debugging.»",
                "options": ["to spend", "spend", "spending", "spent"],
                "correct_idx": 2,
                "explanation": "После end up всегда идёт герундий (V-ing): ended up spending."
            },
            {
                "question": "Что значит «out of the blue»?",
                "options": ["Из-за грусти", "Совершенно неожиданно", "На открытом воздухе", "По плану"],
                "correct_idx": 1,
                "explanation": "Out of the blue = внезапно, как гром среди ясного неба."
            },
            {
                "question": "Какая фраза лучше всего переводит «освоиться / набить руку»?",
                "options": ["make up my mind", "get the hang of it", "put it off", "run out of it"],
                "correct_idx": 1,
                "explanation": "Get the hang of something = понять принцип и уверенно справляться."
            }
        ]
    },

    "en_b2_passive_causative": {
        "unit_number": 8,
        "part_title": "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)",
        "source_inspiration": "Oxford Practice Grammar (Advanced) & Cambridge Academic Passive",
        "reading_minutes": 5,
        "why_when": (
            "**Страдательный залог (Passive Voice)** незаменим, когда **само действие или результат важнее исполнителя** — именно поэтому на нём строится "
            "половина научных статей, технических отчётов и новостей. А конструкция **Causative (`have/get something done`)** решает важнейшую бытовую и рабочую задачу: "
            "показать, что работу сделал **специалист по вашей просьбе** (починил ноутбук, вычитал диплом, проверил код)."
        ),
        "formulas": [
            {
                "title": "1. Универсальная формула Пассива в любом времени",
                "pattern": "be (в нужном времени) + V3 (Past Participle)",
                "normal": "Present Cont: is being trained  |  Present Perf: has been evaluated  |  Modal: must be reviewed",
                "transformed": "The model is being trained / has been evaluated / must be reviewed.",
                "note": "Исполнитель вводится через BY (by experts), а инструмент/метод — через WITH / USING (with a filter)."
            },
            {
                "title": "2. Академический безличный и личный пассив (B2–C1!)",
                "pattern": "It is believed / expected / shown that...  ↔  Subject + is believed / expected + to V1",
                "normal": "People expect that this algorithm will reduce latency.",
                "transformed": "This algorithm is expected to reduce latency.",
                "note": "Личный пассив (`X is expected to…`, `X is known to…`) звучит гораздо лаконичнее и элегантнее в эссе!"
            },
            {
                "title": "3. Causative: сделать чужими руками",
                "pattern": "Subject + have / get + [Object] + V3",
                "normal": "I repaired my laptop. (= сам паял!)",
                "transformed": "I had my laptop repaired. (= отдал мастеру в сервис!)",
                "note": "Порядок слов критичен: сначала объект (my thesis), затем V3 (proofread) — НЕ «I had proofread my thesis»!"
            }
        ],
        "examples": [
            {"en": "All experiments were conducted under identical hardware conditions.", "highlight": "were conducted", "ru": "Все эксперименты проводились в идентичных аппаратных условиях.", "note": "Классический академический пассив в разделе Methodology.", "register": "Academic"},
            {"en": "The new architecture is currently being evaluated on five benchmark datasets.", "highlight": "is currently being evaluated", "ru": "Новая архитектура прямо сейчас оценивается на пяти бенчмарк-датасетах.", "note": "Present Continuous Passive: is + being + V3.", "register": "Paper / Tech"},
            {"en": "Dropout is widely known to reduce co-adaptation of neurons.", "highlight": "is widely known to reduce", "ru": "Широко известно, что dropout снижает взаимную адаптацию нейронов.", "note": "Личный пассив с инфинитивом — визитная карточка C1.", "register": "Academic"},
            {"en": "I had my bachelor's thesis proofread before submitting it.", "highlight": "had my bachelor's thesis proofread", "ru": "Я отдал свою бакалаврскую работу на вычитку перед сдачей.", "note": "Causative: have + Object + V3.", "register": "University"},
            {"en": "All anomalies were removed with a median filter.", "highlight": "with a median filter", "ru": "Все аномалии были удалены с помощью медианного фильтра.", "note": "Инструмент/средство → with (а человек/организация → by).", "register": "Engineering"}
        ],
        "common_mistakes": [
            {"wrong": "The model is training right now by the server.", "right": "The model is being trained right now on the server.", "why": "Если указываете исполнителя или действие направлено на объект, нужен Passive Continuous (is being trained)."},
            {"wrong": "I had repaired my laptop yesterday (если чинил мастер).", "right": "I had my laptop repaired yesterday.", "why": "«I had repaired» — это Past Perfect («я сам починил»). В Causative объект стоит МЕЖДУ had и V3!"},
            {"wrong": "The data was filtered by a script (если речь об инструменте).", "right": "The data was filtered with / using a script.", "why": "Для инструментов и средств в Oxford Grammar рекомендуется with / using."}
        ],
        "academic_tip": "По гайду **Harvard College Writing Center**, не превращайте весь текст в пассив — чередуйте! Используйте **Active («We propose…», «Our experiments show…»)** для ваших собственных решений и выводов, а **Passive («The samples were normalized…»)** — для стандартных процедур и фоновых фактов.",
        "concept_checks": [
            {
                "question": "Вы отдали резюме карьерному консультанту на проверку. Как сказать правильно?",
                "options": ["I had reviewed my CV.", "I had my CV reviewed.", "I reviewed my CV by a consultant.", "I made my CV to review."],
                "correct_idx": 1,
                "explanation": "Causative: have + Object (my CV) + V3 (reviewed)."
            },
            {
                "question": "Преобразуйте в элегантный личный пассив: «It is expected that the model will converge faster.»",
                "options": ["The model is expected converging faster.", "The model expects to converge faster.", "The model is expected to converge faster.", "The model is expecting to converge faster."],
                "correct_idx": 2,
                "explanation": "Subject + is expected + to V1."
            },
            {
                "question": "Выберите правильную форму Present Continuous Passive: «The code ___ right now.»",
                "options": ["is reviewed", "is being reviewed", "has been reviewing", "is reviewing"],
                "correct_idx": 1,
                "explanation": "Действие происходит прямо сейчас над объектом → is being + V3."
            }
        ]
    },

    "en_b2_gerund_infinitive": {
        "unit_number": 9,
        "part_title": "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)",
        "source_inspiration": "Oxford English Grammar Course (Intermediate–Advanced • M. Swan)",
        "reading_minutes": 6,
        "why_when": (
            "Когда в английском идут два глагола подряд, второй глагол принимает форму либо **Gerund (`V-ing`)**, либо **Infinitive (`to V1`)**. "
            "В русском везде просто инфинитив («предложил протестировать», «перестал проверять»), поэтому здесь делают ошибки даже сильные студенты B2. "
            "А у нескольких глаголов (**stop, remember, forget, try, regret**) выбор между `V-ing` и `to V1` **радикально меняет смысл предложения**!"
        ),
        "formulas": [
            {
                "title": "1. Глаголы и фразы, требующие ТОЛЬКО V-ing",
                "pattern": "suggest / avoid / consider / enjoy / risk / mind / deny / admit / be worth / can't help + V-ing",
                "normal": "He suggested to test the model. (❌ самая частая ошибка!)",
                "transformed": "He suggested testing the model. / This paper is worth reading. (✅)",
                "note": "Также после ЛЮБОГО предлога всегда идёт V-ing: look forward TO seeing, be used TO reading, instead OF coding!"
            },
            {
                "title": "2. Глаголы, требующие ТОЛЬКО to V1",
                "pattern": "manage / afford / fail / refuse / tend / agree / decide / promise / seem / appear + to V1",
                "normal": "We managed reproducing the results. (❌)",
                "transformed": "We managed to reproduce the results. (✅)",
                "note": "Tend to + V1 («иметь тенденцию») — отличный глагол для академического хеджирования!"
            },
            {
                "title": "3. Смена смысла: V-ing vs to V1",
                "pattern": "stop doing (бросить) vs stop to do (остановиться, чтобы) | remember doing (помнить прошлое) vs remember to do (не забыть сделать)",
                "normal": "try doing (попробовать способ/эксперимент) vs try to do (приложить усилие)",
                "transformed": "Try lowering the LR (эксперимент) vs Try to solve this proof (усилие).",
                "note": "Запомните простую мнемонику: V-ing часто смотрит на САМ ПРОЦЕСС / ПРОШЛОЕ, а to V1 — на ЦЕЛЬ / БУДУЩЕЕ!"
            },
            {
                "title": "4. Ловушка «used to»",
                "pattern": "used to + V1 (раньше делал, сейчас нет)  vs  be / get used to + V-ing (привыкнуть к)",
                "normal": "I used to wake up at 6 (раньше) vs I'm used to waking up at 6 (я привык!).",
                "transformed": "I'm already used to reading English papers.",
                "note": "Если перед used to есть am/is/are/get — значит «to» здесь предлог, и после него ОБЯЗАТЕЛЕН -ing!"
            }
        ],
        "examples": [
            {"en": "My advisor suggested adding an ablation study to strengthen the paper.", "highlight": "suggested adding", "ru": "Научный руководитель предложил добавить абляционное исследование, чтобы усилить статью.", "note": "Suggest + V-ing (никогда «suggested to add»!).", "register": "Academic"},
            {"en": "I look forward to presenting our findings at the symposium.", "highlight": "look forward to presenting", "ru": "С нетерпением жду презентации наших результатов на симпозиуме.", "note": "Обязательный -ing после предлога to в look forward to.", "register": "Formal Email"},
            {"en": "I stopped drinking coffee after 4 PM so I could sleep better.", "highlight": "stopped drinking", "ru": "Я перестал пить кофе после 16:00, чтобы лучше спать.", "note": "Stop + V-ing = прекратить привычку.", "register": "Everyday"},
            {"en": "Try restarting the kernel if the GPU memory doesn't clear.", "highlight": "Try restarting", "ru": "Попробуй перезапустить ядро, если память GPU не очищается.", "note": "Try + V-ing = попробуй это как способ решения.", "register": "Tech"},
            {"en": "It took a few months to get used to taking exams in English.", "highlight": "get used to taking", "ru": "Понадобилось несколько месяцев, чтобы привыкнуть сдавать экзамены на английском.", "note": "Get used to + V-ing = процесс привыкания.", "register": "University"}
        ],
        "common_mistakes": [
            {"wrong": "She suggested to meet after the lecture.", "right": "She suggested meeting after the lecture (или suggested that we meet).", "why": "После suggest нельзя ставить инфинитив с to."},
            {"wrong": "I look forward to hear from you.", "right": "I look forward to hearing from you.", "why": "В «look forward to» слово to — предлог, после предлога всегда V-ing."},
            {"wrong": "I am used to live in Austria now.", "right": "I am used to living in Austria now.", "why": "Be used to + V-ing («привык жить»), а не to + V1."}
        ],
        "academic_tip": "В академических текстах часто используйте **герундий в роли подлежащего**: *«Normalizing the input features accelerates convergence»* — это звучит намного плотнее и профессиональнее, чем *«When we normalize…»*.",
        "concept_checks": [
            {
                "question": "Выберите правильное предложение:",
                "options": ["He suggested to use a smaller batch size.", "He suggested using a smaller batch size.", "He avoided to use a smaller batch size.", "This book is worth to read."],
                "correct_idx": 1,
                "explanation": "После suggest, avoid и worth всегда идёт герундий (V-ing)."
            },
            {
                "question": "Что означает фраза «He stopped to check his email»?",
                "options": ["Он навсегда перестал проверять почту.", "Он остановился (прервал дела), чтобы проверить почту.", "Он забыл проверить почту.", "Он привык проверять почту."],
                "correct_idx": 1,
                "explanation": "Stop + to V1 указывает ЦЕЛЬ остановки (остановился, чтобы сделать X)."
            },
            {
                "question": "Выберите правильный вариант: «I'm finally getting used to ___ in English every day.»",
                "options": ["speak", "speaking", "spoke", "spoken"],
                "correct_idx": 1,
                "explanation": "Get used to + V-ing → getting used to speaking."
            }
        ]
    },

    "en_b2_relative_participle": {
        "unit_number": 10,
        "part_title": "Часть II · Продвинутая грамматика B2 (Oxford Upper-Intermediate)",
        "source_inspiration": "Oxford Practice Grammar (Advanced) & Harvard Style of Concise Sentences",
        "reading_minutes": 5,
        "why_when": (
            "Как превратить цепочку коротких школьных фраз (*«We trained a model. It used synthetic data. It worked well.»*) в **единое, ёмкое предложение уровня B2–C1**? "
            "Через **Relative Clauses** (`which / who / whose / where`) и их компактное сокращение — **Participle Clauses** (`The model trained on…`, `Having analyzed…`). "
            "Это главный инструмент лаконичности из гайда **Harvard Writing Center**."
        ),
        "formulas": [
            {
                "title": "1. Defining (без запятых) vs Non-defining (с запятыми)",
                "pattern": "Без запятых: which / that / who (уточняет, КАКОЙ именно)  |  С запятыми: , which / , who (НИКОГДА that!)",
                "normal": "Transformers, that were introduced in 2017, changed AI. (❌)",
                "transformed": "Transformers, which were introduced in 2017, changed AI. (✅)",
                "note": "Запомните жёсткое правило: после запятой слово THAT ставить запрещено!"
            },
            {
                "title": "2. Комментарий ко всей фразе: «, which» (НЕ «, what»!)",
                "pattern": "Full Clause, which + Verb(s)...",
                "normal": "The training finished early, what surprised us. (❌ русская калька!)",
                "transformed": "The training finished early, which surprised us. (✅)",
                "note": "В русском мы говорим «, ЧТО нас удивило», но в английском для ссылки на целое предложение ВСЕГДА «, which»!"
            },
            {
                "title": "3. Сокращённые причастные обороты (Participle Clauses)",
                "pattern": "Активное: [Noun] + V-ing  |  Пассивное: [Noun] + V3  |  Предшествующее: Having + V3, Subject + V2",
                "normal": "The model which was trained on clean data... / After we analyzed the logs, we fixed the bug.",
                "transformed": "The model trained on clean data... / Having analyzed the logs, we fixed the bug.",
                "note": "⚠️ Главное правило для «Having + V3»: подлежащее после запятой должно быть ТЕМ ЖЕ, кто выполнил действие!"
            }
        ],
        "examples": [
            {"en": "The algorithm converged in ten epochs, which exceeded our expectations.", "highlight": ", which exceeded", "ru": "Алгоритм сошёлся за десять эпох, что превзошло наши ожидания.", "note": "Запятая + which относится ко всему факту сходимости.", "register": "Academic"},
            {"en": "The model trained on balanced data outperformed the baseline by 6%.", "highlight": "trained on balanced data", "ru": "Модель, обученная на сбалансированных данных, превзошла бейзлайн на 6%.", "note": "Убрали лишнее «which was» — фраза стала в два раза чище!", "register": "Paper"},
            {"en": "Having verified all edge cases, the team merged the pull request.", "highlight": "Having verified", "ru": "Проверив все крайние случаи, команда влила pull request.", "note": "Perfect Participle (Having + V3) показывает завершённый первый шаг.", "register": "Tech / C1"},
            {"en": "Not knowing the exact distribution, we applied a non-parametric test.", "highlight": "Not knowing", "ru": "Не зная точного распределения, мы применили непараметрический тест.", "note": "Отрицание Not всегда стоит прямо перед причастием.", "register": "Academic"},
            {"en": "This is the theorem on which the entire proof depends.", "highlight": "on which", "ru": "Это та теорема, от которой зависит всё доказательство.", "note": "Вынос предлога перед which — признак высокого академического стиля.", "register": "Formal / Math"}
        ],
        "common_mistakes": [
            {"wrong": "He passed the exam on the first try, what made him very happy.", "right": "He passed the exam on the first try, which made him very happy.", "why": "Для отсылки ко всему предыдущему предложению используется только «, which» (не what)."},
            {"wrong": "Python, that is widely used in AI, has clean syntax.", "right": "Python, which is widely used in AI, has clean syntax.", "why": "В non-defining придаточных (выделенных запятыми) слово that запрещено."},
            {"wrong": "Having finished the lab, the laptop shut down.", "right": "Having finished the lab, I shut down the laptop.", "why": "«Висячее причастие» (Dangling Participle): лабораторную закончил Я, а не ноутбук!"}
        ],
        "academic_tip": "Совет **Harvard College Writing Center**: если вы видите в своём черновике связку `which is / which was + V3` (*the dataset which was collected…*), смело вычёркивайте `which was` (*the dataset collected…*) — текст сразу станет динамичнее и академичнее!",
        "concept_checks": [
            {
                "question": "Выберите правильное продолжение: «The server stayed online all night, ___ saved our experiment.»",
                "options": ["what", "that", "which", "who"],
                "correct_idx": 2,
                "explanation": "Для комментария ко всей предыдущей фразе всегда ставится запятая + which."
            },
            {
                "question": "Сократите предложение без потери смысла: «The models which were trained with dropout generalized better.»",
                "options": ["The models training with dropout generalized better.", "The models trained with dropout generalized better.", "The models having trained with dropout generalized better.", "The models to train with dropout generalized better."],
                "correct_idx": 1,
                "explanation": "Пассивное значение («которые были обучены») сокращается до V3: The models trained with dropout."
            },
            {
                "question": "Найдите ошибку «висячего причастия» (Dangling Participle):",
                "options": ["Having fixed the bug, we restarted the server.", "Walking to campus, I listened to a podcast.", "Having trained the model, the accuracy reached 95%.", "Not knowing the answer, she asked the professor."],
                "correct_idx": 2,
                "explanation": "Точность сама не обучала модель! Правильно: Having trained the model, WE achieved 95% accuracy."
            }
        ]
    },

    "en_c1_cleft_emphasis": {
        "unit_number": 15,
        "part_title": "Часть III · Мастерство C1 (Oxford Advanced & Harvard Style)",
        "source_inspiration": "Oxford English Grammar Course (Advanced) & Cambridge C1–C2",
        "reading_minutes": 5,
        "why_when": (
            "На уровне C1 вы управляете **информационным фокусом** предложения так же точно, как режиссёр управляет светом на сцене. "
            "**Cleft Sentences** (`It was X that…`, `What matters most is…`) выделяют главное слово, **Wish / If only / It's high time** "
            "передают тонкие сожаления и срочность, а **формальный Subjunctive** (`recommend that it be…`) — знак настоящего академического C1–C2."
        ),
        "formulas": [
            {
                "title": "1. It-cleft & Wh-cleft (расщеплённые предложения для акцента)",
                "pattern": "It is / was [Фокус] + that / who ...  |  What [подлежащее + глагол] + is / was [Фокус]",
                "normal": "Data quality matters most.",
                "transformed": "What matters most is data quality. / It was layer normalization that stabilized training.",
                "note": "Используйте Cleft, чтобы выделить контраст или главную причину в аргументации."
            },
            {
                "title": "2. Wish / If only & It's high time / would rather",
                "pattern": "wish + V2 (сейчас) | wish + had V3 (прошлое) | wish + would V1 (раздражение) | It's high time + S + V2",
                "normal": "It's high time we refactor this code. (❌)",
                "transformed": "It's high time we refactored this code. / I wish I had started earlier. (✅)",
                "note": "После «It's high time + Subject» и «I'd rather + другой субъект» ВСЕГДА идёт Past Simple (V2), хотя смысл — о настоящем!"
            },
            {
                "title": "3. Формальный Subjunctive (стандарт Oxford / Harvard)",
                "pattern": "suggest / recommend / insist / demand / It is essential + THAT + Subject + V1 (голый глагол!)",
                "normal": "The reviewer recommended that the test is repeated. (❌)",
                "transformed": "The reviewer recommended that the test BE repeated. (✅)",
                "note": "В Subjunctive глагол никогда не получает -s и не меняется на is/was: that he BE, that she SUBMIT, that it NOT fail!"
            }
        ],
        "examples": [
            {"en": "What really sets this architecture apart is its linear memory complexity.", "highlight": "What really sets ... apart is", "ru": "Что действительно выделяет эту архитектуру, так это её линейная сложность по памяти.", "note": "Блестящий Wh-cleft для введения статьи или питча проекта.", "register": "C1 / Academic"},
            {"en": "It was precisely the lack of regularization that caused the model to diverge.", "highlight": "It was precisely ... that", "ru": "Именно отсутствие регуляризации заставило модель разойтись.", "note": "It-cleft точно указывает на виновника проблемы.", "register": "C1 / Tech"},
            {"en": "The committee recommended that the methodology be thoroughly documented.", "highlight": "recommended that ... be", "ru": "Комитет рекомендовал тщательно задокументировать методологию.", "note": "Классический академический Subjunctive.", "register": "Formal / Harvard"},
            {"en": "It's high time we automated our evaluation pipeline.", "highlight": "high time we automated", "ru": "Уже давно пора автоматизировать наш пайплайн оценки.", "note": "High time + Past Simple (automated).", "register": "Work / C1"},
            {"en": "I wish I had documented my experiments more carefully last semester.", "highlight": "wish I had documented", "ru": "Жаль, что я не документировал эксперименты аккуратнее в прошлом семестре.", "note": "Сожаление о прошлом → wish + Past Perfect.", "register": "Everyday / C1"}
        ],
        "common_mistakes": [
            {"wrong": "The reason why I chose AI is because it is fascinating.", "right": "The reason I chose AI is that it is fascinating.", "why": "«The reason is because» — тавтология; грамотный стиль требует «The reason is THAT…»."},
            {"wrong": "It's high time we start preparing.", "right": "It's high time we started preparing.", "why": "После «It's high time + Subject» всегда используется форма Past Simple (started)."},
            {"wrong": "I wish I would know the answer right now.", "right": "I wish I knew the answer right now.", "why": "О самом себе и о состояниях (know, be, have) не говорят «I wish I would…» — только Past Simple (I wish I knew)."}
        ],
        "academic_tip": "В научных рецензиях и деловых рекомендациях Subjunctive (`It is crucial that the dataset be balanced`, `We propose that the threshold be lowered`) мгновенно демонстрирует зрелый уровень C1–C2.",
        "concept_checks": [
            {
                "question": "Выберите правильную форму Subjunctive: «It is vital that every experiment ___ reproducible.»",
                "options": ["is", "was", "be", "being"],
                "correct_idx": 2,
                "explanation": "В формальном Subjunctive после «It is vital/essential that…» используется базовая форма be."
            },
            {
                "question": "Закончите фразу уровня C1: «It's high time we ___ our technical debt.»",
                "options": ["address", "addressed", "will address", "are addressing"],
                "correct_idx": 1,
                "explanation": "После «It's high time + Subject» требуется Past Simple (addressed)."
            },
            {
                "question": "Какой вариант звучит наиболее грамотно (без тавтологии)?",
                "options": ["The reason I failed is because I didn't sleep.", "The reason I failed is that I didn't sleep.", "Why I failed is because I didn't sleep.", "The reason is because I didn't sleep."],
                "correct_idx": 1,
                "explanation": "Правильная конструкция: The reason (why) … is THAT …"
            }
        ]
    },

    "en_c1_reported_hedging": {
        "unit_number": 16,
        "part_title": "Часть III · Мастерство C1 (Oxford Advanced & Harvard Style)",
        "source_inspiration": "Harvard College Writing Center & Manchester Academic Phrasebank",
        "reading_minutes": 5,
        "why_when": (
            "На семинарах, в обзоре литературы (Related Work) и в деловой переписке вы постоянно **пересказываете чужие идеи и задаёте вежливые косвенные вопросы**. "
            "Эта глава закрывает две критические зоны: **прямой порядок слов в косвенных вопросах** (`Could you tell me where the lab IS?`) и "
            "**точные академические глаголы цитирования (Reporting Verbs)** + научное хеджирование (Hedging)."
        ),
        "formulas": [
            {
                "title": "1. Косвенные (вежливые) вопросы — ПРЯМОЙ порядок слов!",
                "pattern": "Could you tell me / Do you know / I wonder  +  wh-word / if / whether  +  Subject + Verb",
                "normal": "Could you tell me where IS the lab? / Do you know what time DOES it start? (❌)",
                "transformed": "Could you tell me where the lab IS? / Do you know what time it starts? (✅)",
                "note": "Инверсия (вопросительный порядок) делается ТОЛЬКО один раз — в самом начале (Could you…), дальше порядок обычный!"
            },
            {
                "title": "2. Академические Reporting Verbs (вместо скучного «say»)",
                "pattern": "Нейтрально: note, observe, report | Позиция: argue, contend, maintain | Уступка: acknowledge, concede | Причина: attribute X to Y",
                "normal": "Smith (2024) says that data helps.",
                "transformed": "Smith (2024) contends that data diversity accounts for the performance gain.",
                "note": "Выбор глагола показывает вашу оценку: «demonstrate» = вы согласны с доказательством; «claim» = относитесь чуть осторожнее."
            },
            {
                "title": "3. Согласование времён (Backshift) в Reported Speech",
                "pattern": "Present → Past  |  Past / Present Perfect → Past Perfect  |  will → would  |  can → could",
                "normal": "Direct: «I will send feedback tomorrow.»",
                "transformed": "Reported: He said (that) he would send feedback the next day.",
                "note": "Если сообщаемый факт остаётся верным всегда (научный закон), сдвиг времени можно не делать."
            }
        ],
        "examples": [
            {"en": "Could you tell me where the machine learning seminar is taking place?", "highlight": "where the machine learning seminar is", "ru": "Не подскажете, где проходит семинар по машинному обучению?", "note": "Прямой порядок слов после where!", "register": "University / Polite"},
            {"en": "Do you happen to know whether the professor holds office hours on Thursdays?", "highlight": "whether the professor holds", "ru": "Вы случайно не знаете, проводит ли профессор консультации по четвергам?", "note": "Do you happen to know whether… — высший пилотаж вежливости.", "register": "Polite / C1"},
            {"en": "The authors attribute the accuracy drop to domain shift.", "highlight": "attribute ... to", "ru": "Авторы приписывают падение точности сдвигу домена.", "note": "Attribute [следствие] TO [причина].", "register": "Academic"},
            {"en": "While critics contend that LLMs merely memorize patterns, recent benchmarks suggest otherwise.", "highlight": "contend that ... suggest otherwise", "ru": "Хотя критики утверждают, что LLM лишь запоминают шаблоны, свежие бенчмарки указывают на обратное.", "note": "Отличный баланс двух позиций в эссе!", "register": "Paper / Debate"},
            {"en": "These results appear to account for the variance observed across trials.", "highlight": "appear to account for", "ru": "Эти результаты, по-видимому, объясняют разброс, наблюдавшийся между запусками.", "note": "Мягкое хеджирование + точный глагол account for.", "register": "Academic"}
        ],
        "common_mistakes": [
            {"wrong": "Can you tell me what does this equation mean?", "right": "Can you tell me what this equation means?", "why": "В косвенном вопросе do/does/did убираются, и порядок слов становится прямым."},
            {"wrong": "He asked me did I finish the report.", "right": "He asked me if / whether I had finished the report.", "why": "Для пересказа вопроса «да/нет» обязательно вставляйте if или whether и прямой порядок слов."},
            {"wrong": "The authors attributed the error with noisy labels.", "right": "The authors attributed the error to noisy labels.", "why": "Правильный предлог: attribute X TO Y."}
        ],
        "academic_tip": "Золотой совет **Harvard Writing Center**: никогда не вставляйте цитату «голышом». Всегда вводите её точным reporting verb (`As Vaswani et al. demonstrate…`, `Building on prior work, Chen argues that…`) — это показывает читателю, как вы оцениваете источник.",
        "concept_checks": [
            {
                "question": "Выберите правильный вежливый косвенный вопрос:",
                "options": ["Could you tell me when does the exam start?", "Could you tell me when starts the exam?", "Could you tell me when the exam starts?", "Could you tell me when did the exam start?"],
                "correct_idx": 2,
                "explanation": "После «Could you tell me» порядок слов строго прямой: when + the exam + starts."
            },
            {
                "question": "Вставьте правильный предлог: «We attribute the faster convergence ___ better initialization.»",
                "options": ["with", "by", "to", "for"],
                "correct_idx": 2,
                "explanation": "Устойчивая академическая модель: attribute [X] TO [Y]."
            },
            {
                "question": "Какой reporting verb лучше всего подходит, когда авторы честно признают слабое место своей модели?",
                "options": ["boast", "acknowledge", "insist", "deny"],
                "correct_idx": 1,
                "explanation": "Acknowledge («признавать ограничение/факт») — стандартный дипломатичный глагол в научных статьях."
            }
        ]
    },

    "en_c1_idioms_collocations": {
        "unit_number": 17,
        "part_title": "Часть III · Мастерство C1 (Oxford Advanced & Harvard Style)",
        "source_inspiration": "Oxford Idioms & Phrasal Verbs (Advanced) • Финальный мост идиоматики C1",
        "reading_minutes": 5,
        "why_when": (
            "Финальный мост идиом на стыке **C1 и реальной карьеры в IT / AI / науке**! В отличие от «устаревших» школьных идиом вроде *raining cats and dogs*, "
            "эти выражения **реально звучат каждый день** на тех-интервью в Google/Meta/стартапах, на научных семинарах, в подкастах и статьях: "
            "`double-edged sword`, `silver bullet`, `diminishing returns`, `shed light on`, `boil down to`, `move the needle`."
        ),
        "formulas": [
            {
                "title": "1. Анализ компромиссов и рисков (Дебаты и Архитектура)",
                "pattern": "a double-edged sword | no silver bullet | diminishing returns | strike a balance | at the expense of",
                "normal": "This has both good and bad sides, and after a while gives less benefit.",
                "transformed": "This is a double-edged sword and quickly hits diminishing returns.",
                "note": "Эти выражения звучат интеллектуально, лаконично и 100% уместны на собеседованиях и защитах!"
            },
            {
                "title": "2. Критическое мышление и резюме",
                "pattern": "boil down to | shed light on | bear in mind | take with a grain of salt | play devil's advocate",
                "normal": "In short, the main point is data quality, and we shouldn't fully trust fake tests.",
                "transformed": "Ultimately, it boils down to data quality — take synthetic benchmarks with a grain of salt.",
                "note": "«Shed light on» и «bear in mind» отлично подходят даже для формальных академических эссе!"
            }
        ],
        "examples": [
            {"en": "Scaling up model size is a double-edged sword: capability rises, yet inference cost skyrockets.", "highlight": "a double-edged sword", "ru": "Масштабирование размера модели — палка о двух концах: возможности растут, но стоимость инференса взлетает.", "note": "Моментально задаёт структуру «плюсы и минусы».", "register": "Tech / Interview"},
            {"en": "Beyond a certain point, adding more synthetic data yields diminishing returns.", "highlight": "yields diminishing returns", "ru": "После определённого порога добавление синтетических данных даёт убывающую отдачу.", "note": "Устойчивая коллокация: yield / hit diminishing returns.", "register": "Academic / Business"},
            {"en": "These visualizations shed light on how attention heads specialize.", "highlight": "shed light on", "ru": "Эти визуализации проливают свет на то, как специализируются головы внимания.", "note": "Уместно прямо в тексте научной статьи!", "register": "Academic / C1"},
            {"en": "Let me play devil's advocate: what if the test distribution shifts next quarter?", "highlight": "play devil's advocate", "ru": "Позвольте выступить адвокатом дьявола: что если тестовое распределение сдвинется в следующем квартале?", "note": "Вежливый способ указать на риск в командном обсуждении.", "register": "Work / Seminar"},
            {"en": "Higher recall often comes at the expense of precision, so we must strike a balance.", "highlight": "at the expense of ... strike a balance", "ru": "Более высокая полнота часто достигается за счёт точности, поэтому нужно найти баланс.", "note": "Две эталонные коллокации C1 в одном предложении.", "register": "ML / Academic"}
        ],
        "common_mistakes": [
            {"wrong": "We should keep in the mind that memory is limited.", "right": "We should bear in mind / keep in mind that memory is limited.", "why": "Устойчивое выражение идёт БЕЗ артикля the: bear in mind / keep in mind."},
            {"wrong": "Higher speed comes on expense of accuracy.", "right": "Higher speed comes at the expense of accuracy.", "why": "Точный предлог: AT the expense OF."},
            {"wrong": "This solution is not a golden bullet.", "right": "This solution is not a silver bullet.", "why": "В английской идиоме пуля всегда серебряная — silver bullet!"}
        ],
        "academic_tip": "Поздравляем! После освоения этой главы у вас в арсенале **полная грамматика A1–C1 + 3 ступени живых идиом (B1 → B2 → C1)**. Дальше в Части IV — чистая специализация под **JKU Linz Artificial Intelligence**!",
        "concept_checks": [
            {
                "question": "Что означает «yield diminishing returns»?",
                "options": ["Приносить всё меньшую дополнительную отдачу по мере роста затрат", "Приводить к немедленному краху системы", "Удваивать прибыль каждый месяц", "Возвращать деньги инвесторам"],
                "correct_idx": 0,
                "explanation": "Diminishing returns = закон убывающей отдачи."
            },
            {
                "question": "Выберите правильный предлог: «Higher accuracy came ___ the expense ___ inference speed.»",
                "options": ["on / for", "at / of", "by / of", "in / from"],
                "correct_idx": 1,
                "explanation": "Устойчивая коллокация C1: AT the expense OF."
            },
            {
                "question": "Какая идиома означает «высказать контраргумент, чтобы проверить прочность идеи»?",
                "options": ["take with a grain of salt", "move the needle", "play devil's advocate", "cut corners"],
                "correct_idx": 2,
                "explanation": "Play devil's advocate — намеренно занять критическую позицию для проверки аргумента."
            }
        ]
    },
}
