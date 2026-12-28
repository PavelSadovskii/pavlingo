"""
Textbook Reading Passages & Cambridge/IELTS-style Comprehension Quizzes
for all 33 textbook units (32 EN A1–C2 / JKU AI + 1 DE A1).

Each entry provides:
- Coherent 3–4 paragraph article (180–300 words for EN, 120–145 words for DE)
- Natural, accurate Russian paragraph-by-paragraph translations
- 5–6 key words/phrases appearing verbatim in the passage
- 3 comprehension questions (main idea, specific detail, inference / vocabulary-in-context)
"""

from typing import Any, Dict

TEXTBOOK_READING: Dict[str, Dict[str, Any]] = {
    # =========================================================================
    # A1–A2 (4 units)
    # =========================================================================
    "en_a1_foundations": {
        "title": "A Quiet Morning Routine in Linz",
        "genre": "💬 История",
        "cefr": "A1",
        "reading_time_min": 2,
        "intro_ru": "Короткий рассказ о буднях студента в Линце — обрати внимание на Present Simple, наречия частоты (always, usually, never) и конструкцию there is / there are.",
        "paragraphs": [
            {
                "en": "My name is Alex, and I am a first-year student in Linz. Every weekday, my alarm rings at seven o'clock, and I always get up immediately. There is a small kitchen in my shared flat, so I usually make black coffee and two slices of toast before my flatmates wake up. I do not eat a heavy breakfast because my first lecture starts early, and I prefer a light meal in the morning.",
                "ru": "Меня зовут Алекс, и я студент первого курса в Линце. Каждый будний день мой будильник звонит в семь часов, и я всегда сразу встаю. В нашей общей квартире есть маленькая кухня, поэтому я обычно готовлю чёрный кофе и два тоста ещё до того, как проснутся соседи. Я не ем плотный завтрак, потому что первая лекция начинается рано, а по утрам я предпочитаю лёгкую еду.",
            },
            {
                "en": "At seven forty-five, I walk to the tram stop near my building. The tram is rarely late, and the ride to campus takes only fifteen minutes. On the tram, I often review ten English words on my phone or listen to a short podcast. There are many students on the same tram, and some of them are my classmates from the computer science course. We smile, say hello, and talk about our timetable for the day.",
                "ru": "В семь сорок пять я иду к трамвайной остановке рядом с домом. Трамвай редко опаздывает, а поездка до кампуса занимает всего пятнадцать минут. В трамвае я часто повторяю десять английских слов в телефоне или слушаю короткий подкаст. В том же трамвае едет много студентов, и некоторые из них — мои одногруппники с курса информатики. Мы улыбаемся, здороваемся и обсуждаем расписание на день.",
            },
            {
                "en": "Campus is very quiet at eight in the morning. The library opens early, and there are comfortable desks by the big windows. Before class, I sit there for twenty minutes, open my notebook, and check my tasks. My friend Anna never drinks coffee, so she brings green tea in a blue thermos. Together, we check our notes and feel ready for a productive day.",
                "ru": "В восемь утра на кампусе очень тихо. Библиотека открывается рано, и у больших окон есть удобные столы. Перед парой я сижу там двадцать минут, открываю тетрадь и проверяю свои задачи. Моя подруга Анна никогда не пьёт кофе, поэтому она приносит зелёный чай в синем термосе. Вместе мы сверяем конспекты и чувствуем себя готовыми к продуктивному дню.",
            },
        ],
        "key_words": [
            {"term": "shared flat", "ru": "совместная квартира (соседи по квартире)"},
            {"term": "tram stop", "ru": "трамвайная остановка"},
            {"term": "rarely late", "ru": "редко опаздывает"},
            {"term": "timetable", "ru": "расписание занятий"},
            {"term": "check my tasks", "ru": "проверить свои задачи"},
            {"term": "productive day", "ru": "продуктивный день"},
        ],
        "questions": [
            {
                "question": "О чём в целом этот текст?",
                "options": [
                    "О спокойном утреннем распорядке студента перед началом занятий.",
                    "О том, как Алекс готовится к сложным экзаменам в выходные.",
                    "О проблемах с общественным транспортом в Линце.",
                    "О том, как выбрать квартиру рядом с университетом.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Весь рассказ шаг за шагом описывает обычное утро Алекса: подъём, завтрак, дорогу на трамвае и 20 минут в библиотеке перед лекцией.",
            },
            {
                "question": "Что Алекс часто делает по дороге на кампус в трамвае?",
                "options": [
                    "Читает утренние новости со своими соседями по квартире.",
                    "Повторяет английские слова или слушает короткий подкаст.",
                    "Доделывает домашнее задание в тетради.",
                    "Пьёт зелёный чай из термоса.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Во втором абзаце прямо сказано: «On the tram, I often review ten English words on my phone or listen to a short podcast.»",
            },
            {
                "question": "Что можно понять о характере Алекса из фразы «I always get up immediately» и третьего абзаца?",
                "options": [
                    "Он не любит общаться со студентами до обеда.",
                    "Он приходит на кампус рано, потому что живёт очень далеко.",
                    "Он любит организованность и спокойное начало дня без спешки.",
                    "Ему трудно вставать по утрам, поэтому он пьёт много кофе.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Алекс сразу встаёт по будильнику, приезжает заранее и спокойно сверяет задачи в тихой библиотеке — это показывает его организованность.",
            },
        ],
    },
    "en_a2_past_future": {
        "title": "The Weekend Trip That Changed My Plans",
        "genre": "💬 История",
        "cefr": "A2",
        "reading_time_min": 2,
        "intro_ru": "История о спонтанной поездке в горы — следи за чередованием Past Simple (неправильные глаголы) и будущих форм going to / will.",
        "paragraphs": [
            {
                "en": "Last Saturday, I planned to stay at home and clean my room. However, at nine in the morning, my cousin Lukas called me with a surprise. He bought two cheap train tickets to Hallstatt and invited me to join him. At first, I hesitated because I had a lot of laundry, but then I thought, 'I will do the housework on Sunday evening instead.' Twenty minutes later, I packed a warm jacket, grabbed my camera, and ran to the station.",
                "ru": "В прошлую субботу я планировал остаться дома и убрать комнату. Однако в девять утра мне позвонил двоюродный брат Лукас с сюрпризом. Он купил два дешёвых билета на поезд до Гальштата и позвал меня с собой. Сначала я сомневался, потому что у меня накопилось много стирки, но потом подумал: «Сделаю домашние дела в воскресенье вечером». Через двадцать минут я упаковал тёплую куртку, схватил фотоаппарат и побежал на вокзал.",
            },
            {
                "en": "The train journey was wonderful. We sat by the window, drank hot chocolate, and watched green hills turn into steep mountains. When we arrived in Hallstatt, the weather was cool and crisp. We walked along the lake, took dozens of photos, and met a friendly photographer from Prague who gave us great advice about lighting. In the afternoon, we ate fresh apple strudel at a tiny bakery and talked for hours about our future dreams.",
                "ru": "Поездка на поезде была замечательной. Мы сидели у окна, пили горячий шоколад и смотрели, как зелёные холмы сменяются крутыми горами. Когда мы приехали в Гальштат, погода была прохладной и свежей. Мы гуляли вдоль озера, сделали десятки фотографий и познакомились с дружелюбным фотографом из Праги, который дал нам отличные советы по свету. Днём мы съели свежий яблочный штрудель в крошечной пекарне и часами говорили о мечтах на будущее.",
            },
            {
                "en": "That simple day trip gave me a completely new hobby. Next month, I am going to join the university photography club and learn how to edit landscapes properly. Lukas is going to save money for a better lens, and together we are going to visit three more Alpine villages before winter starts. Maybe it will rain on our next trip, or maybe we will catch a golden sunrise—either way, I will never say no to a spontaneous invitation again.",
                "ru": "Та простая однодневная поездка подарила мне совершенно новое хобби. В следующем месяце я собираюсь записаться в университетский фотоклуб и научиться грамотно обрабатывать пейзажи. Лукас собирается копить на более хороший объектив, и вместе мы планируем посетить ещё три альпийские деревни до начала зимы. Возможно, в следующей поездке пойдёт дождь, а может, мы застанем золотой рассвет — в любом случае я больше никогда не откажусь от спонтанного приглашения.",
            },
        ],
        "key_words": [
            {"term": "hesitated", "ru": "колебался, сомневался"},
            {"term": "cool and crisp", "ru": "прохладная и свежая (о погоде)"},
            {"term": "dozens of photos", "ru": "десятки фотографий"},
            {"term": "am going to join", "ru": "собираюсь вступить"},
            {"term": "save money for", "ru": "копить деньги на"},
            {"term": "spontaneous invitation", "ru": "спонтанное приглашение"},
        ],
        "questions": [
            {
                "question": "Какова главная мысль рассказа?",
                "options": [
                    "Автор решил переехать в Прагу, чтобы учиться фотографии.",
                    "Спонтанная поездка на выходные вдохновила автора на новое увлечение и планы.",
                    "Домашние дела всегда важнее незапланированных путешествий.",
                    "Поездки на поезде по Австрии стали слишком дорогими для студентов.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В третьем абзаце автор подводит итог: «That simple day trip gave me a completely new hobby», после чего делится конкретными планами на будущее.",
            },
            {
                "question": "Что Лукас собирается сделать в ближайшее время?",
                "options": [
                    "Поехать в Прагу к знакомому фотографу.",
                    "Купить билеты в Гальштат на следующее воскресенье.",
                    "Вступить в университетский фотоклуб.",
                    "Накопить деньги на более качественный объектив.",
                ],
                "correct_idx": 3,
                "explanation_ru": "В тексте сказано: «Lukas is going to save money for a better lens».",
            },
            {
                "question": "Почему в первом абзаце автор использует «I will do the housework», а в третьем — «I am going to join»?",
                "options": [
                    "Will относится к прошлому, а going to — к настоящему.",
                    "Обе формы полностью взаимозаменяемы без разницы в оттенке смысла.",
                    "Will выражает спонтанное решение в момент речи, а going to — уже обдуманный план.",
                    "Going to используется только для прогнозов погоды.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Решение отложить уборку пришло автору спонтанно во время звонка (will), а запись в фотоклуб — заранее сформированное намерение на следующий месяц (be going to).",
            },
        ],
    },
    "en_a2_comparison_quantifiers": {
        "title": "Small Towns or Big Cities for Students?",
        "genre": "🎓 Статья",
        "cefr": "A2",
        "reading_time_min": 2,
        "intro_ru": "Сравнение жизни студента в большом мегаполисе и компактном городе — обращай внимание на степени сравнения и квантификаторы (much, many, a few, enough).",
        "paragraphs": [
            {
                "en": "Every autumn, thousands of students face the same question: is it better to study in a huge capital or in a smaller university town? Big cities certainly offer more choices. There are many museums, dozens of international cafés, and a much wider range of part-time jobs. For ambitious students, a capital can feel more exciting than a quiet town because something interesting happens almost every evening.",
                "ru": "Каждую осень тысячи студентов сталкиваются с одним и тем же вопросом: лучше учиться в огромной столице или в небольшом университетском городе? Большие города, безусловно, предлагают больше возможностей. Там много музеев, десятки интернациональных кафе и гораздо более широкий выбор подработок. Амбициозным студентам столица может казаться более захватывающей, чем тихий город, ведь почти каждый вечер происходит что-то интересное.",
            },
            {
                "en": "However, living in the biggest cities is rarely as cheap as students hope. Rent takes up too much money, and the cheapest flats are often far from campus. As a result, students spend too many hours on crowded buses and underground trains. Even if you earn a little extra cash on weekends, there is often not enough time left for rest, sports, or deep study.",
                "ru": "Однако жизнь в крупнейших городах редко бывает такой дешёвой, как надеются студенты. Аренда забирает слишком много денег, а самые дешёвые квартиры часто находятся далеко от кампуса. В результате студенты тратят слишком много часов в переполненных автобусах и метро. Даже если подрабатывать немного по выходным, часто не остаётся достаточно времени на отдых, спорт или вдумчивую учёбу.",
            },
            {
                "en": "Smaller towns are quieter and much easier to navigate on foot or by bike. You may have fewer concert halls and less nightlife, yet you usually have a few close friends living just ten minutes away. Many graduates say that their happiest years were in medium-sized cities, where life is neither too slow nor too stressful. In the end, the best choice depends on how much noise you enjoy and how much space you need to focus.",
                "ru": "Небольшие города тише, и по ним гораздо проще передвигаться пешком или на велосипеде. Возможно, там меньше концертных залов и не такая бурная ночная жизнь, но обычно рядом, всего в десяти минутах ходьбы, живут несколько близких друзей. Многие выпускники говорят, что их самые счастливые годы прошли в городах среднего размера, где жизнь не слишком медленная, но и не слишком напряжённая. В конечном счёте лучший выбор зависит от того, сколько шума вам нравится и сколько пространства нужно для концентрации.",
            },
        ],
        "key_words": [
            {"term": "wider range of", "ru": "более широкий выбор"},
            {"term": "as cheap as", "ru": "такой же дешёвый, как"},
            {"term": "too many hours", "ru": "слишком много часов"},
            {"term": "not enough time", "ru": "недостаточно времени"},
            {"term": "on foot or by bike", "ru": "пешком или на велосипеде"},
            {"term": "medium-sized cities", "ru": "города среднего размера"},
        ],
        "questions": [
            {
                "question": "К какому выводу приходит автор статьи?",
                "options": [
                    "Столицы всегда лучше для карьеры, несмотря на любые расходы.",
                    "Маленькие города подходят абсолютно всем студентам без исключения.",
                    "Идеальный город зависит от личных предпочтений студента в темпе жизни и концентрации.",
                    "Студентам вообще не стоит подрабатывать во время учёбы.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В финальном предложении автор подытоживает: «In the end, the best choice depends on how much noise you enjoy and how much space you need to focus.»",
            },
            {
                "question": "Какой главный недостаток дешёвых квартир в больших городах упоминается во втором абзаце?",
                "options": [
                    "В них слишком шумно по вечерам.",
                    "В них нельзя жить вместе с друзьями.",
                    "Они находятся в старых зданиях без интернета.",
                    "Они часто расположены далеко от кампуса, из-за чего много времени уходит на дорогу.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце указано: «the cheapest flats are often far from campus. As a result, students spend too many hours on crowded buses and underground trains.»",
            },
            {
                "question": "Что означает слово «navigate» в фразе «much easier to navigate on foot or by bike»?",
                "options": [
                    "Ориентироваться и перемещаться по городу.",
                    "Выбирать университетский курс.",
                    "Оплачивать аренду жилья.",
                    "Искать подработку на выходные.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Контекст «on foot or by bike» (пешком или на велосипеде) ясно указывает на значение «ориентироваться и передвигаться по местности».",
            },
        ],
    },
    "en_a2_everyday_situations": {
        "title": "A Busy Saturday in the City Centre",
        "genre": "💬 История",
        "cefr": "A2",
        "reading_time_min": 2,
        "intro_ru": "Живые бытовые ситуации в городе — обрати внимание на вежливые просьбы (Could I..., Would you like...), ориентирование и покупки.",
        "paragraphs": [
            {
                "en": "On Saturday morning, Maya had a long list of errands in the city centre. First, she stopped at a bakery near the main square. 'Good morning! Could I have two wholemeal rolls and a cappuccino to take away, please?' she asked politely. The cashier smiled and replied, 'Of course. Would you like oat milk or regular milk today?' Maya paid by card, thanked him, and headed down the street.",
                "ru": "В субботу утром у Майи был длинный список дел в центре города. Сначала она зашла в пекарню рядом с главной площадью. «Доброе утро! Можно мне две цельнозерновые булочки и капучино с собой, пожалуйста?» — вежливо попросила она. Кассир улыбнулся и ответил: «Конечно. Вам сегодня на овсяном или на обычном молоке?» Майя оплатила картой, поблагодарила его и пошла дальше по улице.",
            },
            {
                "en": "Next, she needed a new pair of trainers for the gym. Inside the sports shop, she tried on a medium size, but they felt a bit tight around the toes. 'Excuse me, do you have these in a size larger?' she asked a shop assistant. He checked the stockroom and brought out the next size within two minutes. They fitted comfortably, and there was even a twenty-percent student discount at the till.",
                "ru": "Дальше ей понадобилась новая пара кроссовок для спортзала. В спортивном магазине она примерила средний размер, но они оказались немного тесноваты в носке. «Извините, у вас есть такие же на размер больше?» — спросила она продавца. Он проверил склад и через две минуты вынес следующий размер. Они сели удобно, а на кассе даже оказалась двадцатипроцентная студенческая скидка.",
            },
            {
                "en": "Before going home, Maya wanted to collect a parcel from a new post office on River Street, but she could not find the entrance. She approached an older couple and said, 'Excuse me, could you tell me how to get to the post office?' They pointed past the bookshop and told her to turn left at the traffic lights. Ten minutes later, Maya was back on the bus with her parcel, her new shoes, and a feeling of quiet satisfaction.",
                "ru": "Перед возвращением домой Майя хотела забрать посылку из нового почтового отделения на Ривер-стрит, но не могла найти вход. Она подошла к пожилой паре и сказала: «Извините, не подскажете, как пройти на почту?» Они указали за книжный магазин и сказали повернуть налево у светофора. Через десять минут Майя уже ехала обратно в автобусе с посылкой, новыми кроссовками и чувством тихого удовлетворения.",
            },
        ],
        "key_words": [
            {"term": "to take away", "ru": "с собой (на вынос)"},
            {"term": "tried on", "ru": "примерила"},
            {"term": "a bit tight", "ru": "немного тесноваты"},
            {"term": "student discount", "ru": "студенческая скидка"},
            {"term": "collect a parcel", "ru": "забрать посылку"},
            {"term": "turn left at the traffic lights", "ru": "повернуть налево у светофора"},
        ],
        "questions": [
            {
                "question": "В каком порядке Майя выполнила свои субботние дела?",
                "options": [
                    "Пекарня → книжный магазин → почта.",
                    "Спортивный магазин → пекарня → почта.",
                    "Почта → спортивный магазин → пекарня.",
                    "Пекарня → спортивный магазин → почта.",
                ],
                "correct_idx": 3,
                "explanation_ru": "В тексте чёткие маркеры порядка: «First, she stopped at a bakery», «Next, she needed a new pair of trainers», «Before going home, Maya wanted to collect a parcel».",
            },
            {
                "question": "Почему Майя не купила первую пару кроссовок, которую примерила?",
                "options": [
                    "Они были немного тесными в области пальцев.",
                    "Ей не понравился их цвет.",
                    "Продавец не смог найти вторую кроссовку на складе.",
                    "На них не действовала студенческая скидка.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Во втором абзаце говорится: «they felt a bit tight around the toes», поэтому она попросила размер побольше.",
            },
            {
                "question": "Что означает слово «errands» в первом предложении «had a long list of errands»?",
                "options": [
                    "Спортивные упражнения в тренажёрном зале.",
                    "Мелкие повседневные дела и поручения вне дома.",
                    "Продукты для праздничного ужина.",
                    "Сложные домашние задания по учёбе.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Из контекста видно, что Майя зашла в пекарню, купила кроссовки и забрала посылку — именно такие бытовые дела в городе называются errands.",
            },
        ],
    },
    # =========================================================================
    # B1 (5 units)
    # =========================================================================
    "en_b1_perfect_vs_past": {
        "title": "Five Years Since My First Line of Code",
        "genre": "🎓 Статья",
        "cefr": "B1",
        "reading_time_min": 2,
        "intro_ru": "Личный взгляд на путь в программировании — сравнивай завершённые события в Past Simple с опытом и результатом к настоящему моменту в Present Perfect.",
        "paragraphs": [
            {
                "en": "I wrote my very first line of Python in October 2021, sitting at an old kitchen table with a borrowed laptop. At that time, I knew almost nothing about software, and it took me two full hours just to fix a missing bracket. Since that rainy evening, however, programming has completely reshaped the way I solve everyday problems. Over the past five years, I have built small tools for my studies, collaborated with students across Europe, and learned to stay calm when an error message fills the screen.",
                "ru": "Свою самую первую строчку на Python я написал в октябре 2021 года, сидя за старым кухонным столом с одолженным ноутбуком. В то время я почти ничего не знал о разработке, и у меня ушло целых два часа только на то, чтобы найти пропущенную скобку. Однако с того дождливого вечера программирование полностью изменило то, как я решаю повседневные задачи. За последние пять лет я создал небольшие инструменты для учёбы, поработал вместе со студентами по всей Европе и научился сохранять спокойствие, когда экран заполняет сообщение об ошибке.",
            },
            {
                "en": "The biggest turning point happened two summers ago, when I joined a local coding workshop in Vienna. During that week, a mentor showed us how to read documentation instead of blindly copying solutions from forums. I have used her advice on every single project since then. Recently, I have also started contributing to an open-source library for language learners, although I have not yet submitted my largest feature.",
                "ru": "Главный переломный момент случился два лета назад, когда я попал на локальный воркшоп по программированию в Вене. В течение той недели наставница показала нам, как читать документацию, вместо того чтобы вслепую копировать решения с форумов. С тех пор я пользуюсь её советом в каждом проекте. Недавно я также начал участвовать в open-source библиотеке для изучающих языки, хотя свою самую крупную функцию ещё не отправил.",
            },
            {
                "en": "Friends sometimes ask whether I have ever regretted choosing such a demanding field. Honestly, there were moments last winter when a stubborn bug nearly made me give up. Still, looking back at how far I have come since that first bracket error, the frustration feels tiny. I have already gained skills I once thought were impossible, and the best part is knowing that the journey has only just begun.",
                "ru": "Друзья иногда спрашивают, жалел ли я когда-нибудь о выборе столь требовательной области. Честно говоря, прошлой зимой бывали моменты, когда упрямый баг едва не заставил меня сдаться. И всё же, оглядываясь на то, какой путь я прошёл со времён той первой ошибки со скобкой, разочарование кажется крошечным. Я уже освоил навыки, которые когда-то считал невозможными, и лучшее в этом — осознание, что путь только-только начался.",
            },
        ],
        "key_words": [
            {"term": "reshaped the way", "ru": "изменило то, как..."},
            {"term": "turning point", "ru": "переломный момент"},
            {"term": "blindly copying", "ru": "вслепую копировать"},
            {"term": "since then", "ru": "с тех пор"},
            {"term": "stubborn bug", "ru": "упрямая ошибка в коде"},
            {"term": "has only just begun", "ru": "только-только началось"},
        ],
        "questions": [
            {
                "question": "Что автор считает самым важным поворотным моментом в своём обучении?",
                "options": [
                    "Отправку самой крупной функции в open-source проект.",
                    "Покупку первого собственного ноутбука в 2021 году.",
                    "Воркшоп в Вене, где его научили работать с документацией.",
                    "Момент прошлой зимой, когда он чуть не бросил программирование.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Во втором абзаце прямо сказано: «The biggest turning point happened two summers ago, when I joined a local coding workshop in Vienna.»",
            },
            {
                "question": "Какое утверждение верно относительно участия автора в open-source библиотеке?",
                "options": [
                    "Он работает над ней уже пять лет.",
                    "Он начал участвовать недавно, но главную функцию ещё не отправил.",
                    "Он уже отправил свою самую большую функцию и закрыл проект.",
                    "Он сам основал эту библиотеку вместе с наставницей из Вены.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В тексте указано: «Recently, I have also started contributing... although I have not yet submitted my largest feature.»",
            },
            {
                "question": "Почему в предложении «there were moments last winter...» использован Past Simple, а в «I have already gained skills» — Present Perfect?",
                "options": [
                    "Прошлая зима — завершённый период в прошлом, а приобретённые навыки важны как результат к сегодняшнему дню.",
                    "Present Perfect используется только с точными датами вроде 2021 года.",
                    "Past Simple используется только в отрицательных предложениях.",
                    "Глагол gain нельзя употреблять в Past Simple.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Конкретный завершённый отрезок времени (last winter) требует Past Simple, а накопленный к настоящему моменту опыт с маркером already — Present Perfect.",
            },
        ],
    },
    "en_b1_continuous_narrative": {
        "title": "The Night the Campus Power Went Out",
        "genre": "💬 История",
        "cefr": "B1",
        "reading_time_min": 2,
        "intro_ru": "Динамичная история с ночного кампуса — следи за связкой Past Continuous (фон действия), Past Simple (внезапное событие) и Past Perfect (предпрошедшее).",
        "paragraphs": [
            {
                "en": "It was nearly nine o'clock on a stormy Thursday evening, and rain was drumming loudly against the windows of the Science Park building. Inside the study lounge, about ten students were preparing for Friday's statistics test. I was finishing the last chart of my presentation while my partner, Elena, was double-checking our formulas on the whiteboard. Luckily, I had already saved a backup copy of our slides to the cloud five minutes earlier.",
                "ru": "Был почти девятый час дождливого четверга, и ливень громко барабанил по окнам корпуса Science Park. Внутри учебной зоны около десяти студентов готовились к пятничному тесту по статистике. Я доделывал последний график своей презентации, пока моя напарница Елена перепроверяла формулы на доске. К счастью, за пять минут до этого я уже сохранил резервную копию наших слайдов в облако.",
            },
            {
                "en": "Suddenly, a bright flash of lightning lit up the hallway, and every single light went out at once. The ceiling lamps died, the projectors hummed to silence, and someone in the back row dropped a stack of textbooks in surprise. Outside, strong gusts of wind were bending the trees along the path. Because most students had forgotten to bring power banks, phone torches quickly became our only source of light.",
                "ru": "Внезапно яркая вспышка молнии осветила коридор, и абсолютно весь свет погас в одно мгновение. Потолочные лампы потухли, проекторы затихли, а кто-то на заднем ряду от неожиданности уронил стопку учебников. Снаружи сильные порывы ветра гнули деревья вдоль дорожки. Поскольку большинство студентов забыли взять пауэрбанки, фонарики телефонов быстро стали нашим единственным источником света.",
            },
            {
                "en": "Instead of panicking, we gathered around a long table in the centre of the room. While a technician was inspecting the fuse box downstairs, we started explaining tricky statistics problems to one another in the dark, using only paper notebooks illuminated by two phones. By the time the power finally came back forty minutes later, we had solved three past exam papers and made four new friends. Even now, we still laugh whenever the lights flicker in that room.",
                "ru": "Вместо того чтобы паниковать, мы собрались вокруг длинного стола в центре комнаты. Пока техник внизу проверял электрощиток, мы начали объяснять друг другу сложные задачи по статистике в темноте, пользуясь только бумажными тетрадями при свете двух телефонов. К тому моменту, как через сорок минут электричество наконец вернулось, мы успели прорешать три прошлогодних экзаменационных варианта и завести четверых новых друзей. Даже сейчас мы смеёмся всякий раз, когда в той аудитории мигает свет.",
            },
        ],
        "key_words": [
            {"term": "double-checking", "ru": "перепроверяя"},
            {"term": "backup copy", "ru": "резервная копия"},
            {"term": "went out at once", "ru": "погас в одно мгновение"},
            {"term": "gusts of wind", "ru": "порывы ветра"},
            {"term": "by the time", "ru": "к тому времени как"},
            {"term": "lights flicker", "ru": "свет мигает"},
        ],
        "questions": [
            {
                "question": "Что спасло презентацию автора от потери данных во время отключения света?",
                "options": [
                    "У его ноутбука была полностью заряженная батарея.",
                    "Техник восстановил питание через две минуты.",
                    "Елена переписала все слайды на маркерную доску.",
                    "Он успел сохранить резервную копию в облако за пять минут до этого.",
                ],
                "correct_idx": 3,
                "explanation_ru": "В конце первого абзаца автор отмечает: «Luckily, I had already saved a backup copy of our slides to the cloud five minutes earlier.»",
            },
            {
                "question": "Чем студенты занялись, пока ждали возвращения электричества?",
                "options": [
                    "Сразу разошлись по домам под дождём.",
                    "Спустились вниз помогать технику чинить щиток.",
                    "Собрались за общим столом и вместе разбирали задачи по статистике.",
                    "Искали пауэрбанки по всему зданию Science Park.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В третьем абзаце описано, как студенты сели вокруг стола и разбирали сложные задачи в бумажных тетрадях при свете телефонов.",
            },
            {
                "question": "Какую роль играет форма «had solved» в предложении «By the time the power finally came back..., we had solved three past exam papers»?",
                "options": [
                    "Показывает, что решение задач завершилось ещё до момента, когда включили свет.",
                    "Показывает, что студенты начали решать задачи только после включения света.",
                    "Описывает повторяющуюся привычку каждый четверг.",
                    "Указывает, что задача так и осталась нерешённой.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Конструкция «By the time + Past Simple, ... Past Perfect» подчёркивает, что к моменту возвращения света (прошедшее событие) работа над тремя вариантами уже была выполнена.",
            },
        ],
    },
    "en_b1_modals": {
        "title": "Rules for Surviving Your First Remote Internship",
        "genre": "💼 Кейс",
        "cefr": "B1",
        "reading_time_min": 2,
        "intro_ru": "Практический гид по первой удалённой стажировке — обрати внимание на модальные глаголы обязанности (must, have to), запрета (mustn't), совета (should) и догадки (might, can't be).",
        "paragraphs": [
            {
                "en": "Starting your first remote internship can feel exciting and slightly confusing at the same time. In a traditional office, you can simply glance across the desk to see whether a colleague is busy. Online, however, you have to communicate much more intentionally. For example, you should post a brief morning update in the team channel so your manager knows what you are working on and whether anything is blocking you.",
                "ru": "Начало первой удалённой стажировки может одновременно вдохновлять и немного сбивать с толку. В обычном офисе можно просто бросить взгляд через стол и понять, занят ли коллега. В онлайне же приходится общаться гораздо осознаннее. Например, стоит публиковать короткую утреннюю сводку в командном чате, чтобы руководитель знал, над чем ты работаешь и не мешает ли тебе какая-нибудь проблема.",
            },
            {
                "en": "New interns often think they must solve every technical issue completely alone to prove themselves. That is a mistake. If you have been stuck on the same problem for more than an hour, you ought to ask a clear, structured question. At the same time, you mustn't share confidential client data in public chats or upload private code to personal repositories—security rules apply just as strictly at home as they do at headquarters.",
                "ru": "Новые стажёры часто думают, что обязаны решать каждую техническую проблему в полном одиночестве, чтобы проявить себя. Это ошибка. Если вы застряли на одной задаче дольше часа, следует задать чёткий, структурированный вопрос. В то же время категорически нельзя публиковать конфиденциальные данные клиентов в открытых чатах или загружать закрытый код в личные репозитории — правила безопасности дома действуют так же строго, как и в главном офисе.",
            },
            {
                "en": "You also need to protect your own energy. When a teammate takes two hours to reply, it can't be because they dislike you; they might be in a client meeting or working in another time zone. You don't have to stay glued to your screen past six o'clock just to look active. Good managers judge interns by reliable results, and once you build steady habits, you will be able to enjoy the freedom remote work offers.",
                "ru": "Нужно также беречь собственные силы. Если коллега отвечает через два часа, это точно не потому, что вы ему не нравитесь; возможно, он на встрече с клиентом или работает в другом часовом поясе. Вам не обязательно сидеть приклеенным к экрану после шести вечера лишь ради видимости активности. Хорошие руководители оценивают стажёров по надёжному результату, и как только вы выстроите устойчивые привычки, вы сможете по-настоящему оценить свободу удалённой работы.",
            },
        ],
        "key_words": [
            {"term": "morning update", "ru": "утренняя сводка по задачам"},
            {"term": "prove themselves", "ru": "проявить себя, доказать свою ценность"},
            {"term": "confidential client data", "ru": "конфиденциальные данные клиентов"},
            {"term": "time zone", "ru": "часовой пояс"},
            {"term": "glued to your screen", "ru": "приклеенным к экрану"},
            {"term": "reliable results", "ru": "надёжные результаты"},
        ],
        "questions": [
            {
                "question": "Какова основная цель этой статьи?",
                "options": [
                    "Дать новым удалённым стажёрам практические советы по общению, безопасности и балансу.",
                    "Объяснить, как руководителям контролировать время работы сотрудников.",
                    "Доказать, что удалённые стажировки хуже офисных.",
                    "Рассказать историю одного неудачного проекта из-за утечки данных.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Текст последовательно разбирает три столпа успешной удалённой стажировки: коммуникацию, информационную безопасность и личные границы.",
            },
            {
                "question": "Что автор советует сделать, если стажёр застрял на задаче больше чем на час?",
                "options": [
                    "Выложить фрагмент кода на публичный форум.",
                    "Продолжать разбираться в одиночку до конца дня.",
                    "Отложить задачу до следующей недели.",
                    "Задать команде чёткий и структурированный вопрос.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце написано: «If you have been stuck on the same problem for more than an hour, you ought to ask a clear, structured question.»",
            },
            {
                "question": "В чём разница между «you mustn't share confidential client data» и «you don't have to stay glued to your screen»?",
                "options": [
                    "Оба выражения означают мягкий дружеский совет.",
                    "Первое выражает строгий запрет, а второе — отсутствие необходимости.",
                    "Первое относится только к стажёрам, а второе — к руководителям.",
                    "Второе является более строгим запретом, чем первое.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Mustn't запрещает действие (нельзя разглашать данные), тогда как don't have to снимает обязанность (не обязательно сидеть после шести).",
            },
        ],
    },
    "en_b1_articles_preps": {
        "title": "Why the Brain Loves a Quiet Walk in the Park",
        "genre": "🔬 Научпоп",
        "cefr": "B1",
        "reading_time_min": 2,
        "intro_ru": "Научно-популярная заметка о влиянии прогулок на память и внимание — следи за артиклями (a, the, нулевой артикль с абстракциями) и предлогами (in, on, at, through).",
        "paragraphs": [
            {
                "en": "When people feel tired after hours in front of a computer screen, their first instinct is often to drink another cup of coffee or scroll through social media. Yet psychology research points to a much simpler remedy: a twenty-minute walk in nature. Notice that scientists talk about attention as a limited resource. During intense study, the brain works hard to filter out distractions, and by late afternoon, mental energy runs low.",
                "ru": "Когда люди чувствуют усталость после долгих часов перед экраном компьютера, их первый порыв — выпить ещё чашку кофе или полистать соцсети. Однако исследования в области психологии указывают на гораздо более простое средство: двадцатиминутную прогулку на природе. Учёные рассматривают внимание как ограниченный ресурс. Во время интенсивной учёбы мозг усиленно отфильтровывает помехи, и к концу дня умственная энергия истощается.",
            },
            {
                "en": "Walking through a green park gives the mind a completely different kind of input. Unlike a busy road filled with traffic lights and advertisements, trees, birds, and open paths do not demand sharp focus. Psychologists call this state 'soft fascination.' As you move across a quiet lawn or along a river at a steady pace, your working memory gets a chance to reset without falling asleep.",
                "ru": "Прогулка через зелёный парк даёт разуму совершенно иной тип впечатлений. В отличие от оживлённой дороги со светофорами и рекламой, деревья, птицы и открытые тропинки не требуют жёсткой фокусировки. Психологи называют это состояние «мягким увлечением». Когда вы идёте по тихому газону или вдоль реки в спокойном темпе, рабочая память получает возможность перезагрузиться, не впадая в сонливость.",
            },
            {
                "en": "In one well-known experiment, university students walked either along a city street or through an arboretum before taking a memory test. On average, the group that walked among trees scored twenty percent higher than the urban group. Best of all, the benefit appeared even on cloudy autumn days. So the next time a difficult chapter refuses to make sense, leave your phone on the desk and step outside for a short loop around the nearest park.",
                "ru": "В одном известном эксперименте студенты университета перед тестом на память гуляли либо по городской улице, либо по дендрарию. В среднем группа, гулявшая среди деревьев, набрала на двадцать процентов больше баллов, чем «городская» группа. Самое приятное, что эффект проявлялся даже в пасмурные осенние дни. Так что в следующий раз, когда сложная глава откажется укладываться в голове, оставьте телефон на столе и выйдите на короткий круг по ближайшему парку.",
            },
        ],
        "key_words": [
            {"term": "limited resource", "ru": "ограниченный ресурс"},
            {"term": "filter out distractions", "ru": "отфильтровывать отвлекающие факторы"},
            {"term": "soft fascination", "ru": "«мягкое увлечение» (ненапряжённое внимание)"},
            {"term": "at a steady pace", "ru": "в спокойном, ровном темпе"},
            {"term": "on average", "ru": "в среднем"},
            {"term": "refuses to make sense", "ru": "никак не укладывается в голове"},
        ],
        "questions": [
            {
                "question": "Почему прогулка в парке восстанавливает внимание лучше, чем прогулка вдоль оживлённой дороги?",
                "options": [
                    "В парке воздух всегда теплее, чем на городских улицах.",
                    "В парке студенты обычно ходят намного быстрее.",
                    "На городских улицах запрещено слушать музыку в наушниках.",
                    "Природная среда не требует напряжённой фокусировки и даёт рабочей памяти перезагрузиться.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце объясняется, что деревья и тропинки не требуют резкого внимания, вызывая состояние «soft fascination» и позволяя рабочей памяти восстановиться.",
            },
            {
                "question": "Какой результат показал эксперимент со студентами из третьего абзаца?",
                "options": [
                    "Студенты, пившие кофе, справились лучше обеих групп.",
                    "Обе группы показали одинаковые результаты, но гулявшие в парке чувствовали себя веселее.",
                    "Группа, гулявшая среди деревьев, набрала в среднем на 20% больше баллов в тесте на память.",
                    "Эффект прогулки работал только в солнечную летнюю погоду.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В тексте указано: «On average, the group that walked among trees scored twenty percent higher than the urban group», причём даже в пасмурные осенние дни.",
            },
            {
                "question": "Почему в предложении «scientists talk about attention as a limited resource» перед словом «attention» нет артикля?",
                "options": [
                    "Потому что это неисчисляемое абстрактное существительное в общем смысле.",
                    "Потому что слово attention стоит во множественном числе.",
                    "Потому что перед ним стоит предлог about.",
                    "Потому что это имя собственное.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Абстрактные неисчисляемые понятия, когда о них говорят вообще (attention, psychology, nature), употребляются в английском с нулевым артиклем.",
            },
        ],
    },
    "en_b1_idioms_bridge": {
        "title": "Breaking the Ice at an International Hackathon",
        "genre": "💬 История",
        "cefr": "B1",
        "reading_time_min": 2,
        "intro_ru": "История о том, как незнакомая команда сработалась на 48-часовом хакатоне — обращай внимание на живые идиомы уровня B1 (break the ice, on the same page, figure out).",
        "paragraphs": [
            {
                "en": "When I signed up for my first international hackathon in Graz, I did not know a single person on my assigned team. For the first ten minutes, everyone stared nervously at their laptops until Marta, a designer from Warsaw, suggested a quick game to break the ice. Each of us had to share one funny tech disaster from our past. Within minutes, the awkward silence vanished, and we were laughing like old friends.",
                "ru": "Когда я записался на свой первый международный хакатон в Граце, я не знал ни одного человека из назначенной мне команды. Первые десять минут все нервно смотрели в свои ноутбуки, пока Марта, дизайнер из Варшавы, не предложила короткую игру, чтобы растопить лёд. Каждый должен был рассказать об одном смешном техническом провале из прошлого. Через несколько минут неловкое молчание исчезло, и мы смеялись как старые друзья.",
            },
            {
                "en": "Before writing a single line of code, we spent an hour sketching ideas on sticky notes to make sure we were all on the same page. At first, we could not make up our minds between a recycling scanner and a study-buddy app. Eventually, we figured out that the study app was far more realistic to build in forty-eight hours. We divided the roles clearly and promised to keep an eye on the clock so we would not leave the demo until the last minute.",
                "ru": "Прежде чем написать хоть строчку кода, мы целый час накидывали идеи на стикерах, чтобы убедиться, что все понимают задачу одинаково. Сначала мы не могли определиться между сканером для сортировки мусора и приложением для поиска напарников по учёбе. В конце концов мы поняли, что учебное приложение гораздо реальнее собрать за сорок восемь часов. Мы чётко разделили роли и договорились следить за временем, чтобы не откладывать демо на последнюю минуту.",
            },
            {
                "en": "By Sunday afternoon, our prototype worked smoothly, even though the design was simple. We did not win first place, yet the judges praised our teamwork and clear presentation. At the end of the day, the prize mattered far less than what we learned about trusting strangers under pressure. Two months later, the four of us still keep in touch and are already planning our next project together.",
                "ru": "К воскресенью наш прототип работал без сбоев, пусть дизайн и был простым. Мы не заняли первое место, однако жюри высоко оценило нашу командную работу и ясную презентацию. В конечном счёте приз оказался куда менее важен, чем опыт доверия незнакомцам в условиях цейтнота. Спустя два месяца мы вчетвером всё ещё поддерживаем связь и уже планируем следующий совместный проект.",
            },
        ],
        "key_words": [
            {"term": "break the ice", "ru": "растопить лёд, снять напряжение при знакомстве"},
            {"term": "on the same page", "ru": "на одной волне, одинаково понимать задачу"},
            {"term": "make up our minds", "ru": "принять решение, определиться"},
            {"term": "figured out", "ru": "разобрались, поняли"},
            {"term": "keep an eye on", "ru": "присматривать, следить за"},
            {"term": "at the end of the day", "ru": "в конечном счёте, в итоге"},
        ],
        "questions": [
            {
                "question": "Что помогло команде преодолеть неловкость в самом начале хакатона?",
                "options": [
                    "Они обнаружили, что все учатся в одном университете.",
                    "Они сразу начали писать код без разговоров.",
                    "Марта предложила рассказать по одной смешной истории о прошлых технических неудачах.",
                    "Организаторы выдали им готовый сценарий проекта.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В первом абзаце описано, как Марта предложила игру с историями о смешных технических провалах («share one funny tech disaster»), после чего напряжение исчезло.",
            },
            {
                "question": "Почему команда выбрала учебное приложение вместо сканера переработки?",
                "options": [
                    "Его было реалистичнее сделать за 48 часов.",
                    "Жюри подсказало им эту тему.",
                    "У Марты уже был готовый дизайн для него.",
                    "Никто в команде не интересовался экологией.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Во втором абзаце указано: «we figured out that the study app was far more realistic to build in forty-eight hours.»",
            },
            {
                "question": "Что означает выражение «keep an eye on the clock» во втором абзаце?",
                "options": [
                    "Работать всю ночь без сна.",
                    "Починить сломанные часы в зале.",
                    "Отменить презентацию, если не хватает времени.",
                    "Внимательно следить за оставшимся временем.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Идиома «keep an eye on something» означает «присматривать/следить за чем-то» — здесь за временем, чтобы успеть подготовить демонстрацию.",
            },
        ],
    },
    # =========================================================================
    # B2 (8 units)
    # =========================================================================
    "en_b2_passive_causative": {
        "title": "How Modern Textbooks Are Redesigned Behind the Scenes",
        "genre": "🔬 Научпоп",
        "cefr": "B2",
        "reading_time_min": 2,
        "intro_ru": "Взгляд за кулисы создания современных учебников — обращай внимание на Passive Voice в разных временах и каузативные конструкции have/get something done.",
        "paragraphs": [
            {
                "en": "For decades, language textbooks were written primarily by a single grammarian working in quiet isolation. Today, however, an academic course is rarely produced that way. Before a single unit is published, thousands of real classroom recordings are analysed by corpus linguists to see which expressions native speakers actually use. Outdated dialogues about fax machines and travel agencies have been replaced with authentic conversations about remote work, data privacy, and urban mobility.",
                "ru": "Десятилетиями учебники иностранных языков писались в основном одним грамматистом в тихом уединении. Однако сегодня академический курс редко создаётся таким образом. Прежде чем будет опубликована хотя бы одна глава, тысячи реальных записей живой речи анализируются корпусными лингвистами, чтобы понять, какие выражения носители действительно используют. Устаревшие диалоги о факсах и турагентствах были заменены живыми беседами об удалённой работе, приватности данных и городской мобильности.",
            },
            {
                "en": "Design and accessibility now play an equally crucial role. Major publishers regularly have their draft layouts tested by eye-tracking labs to discover where learners hesitate or lose focus. If a grammar table looks overcrowded, editors get the page restructured until the hierarchy feels effortless. They also have every listening script recorded by actors with varied regional accents so that students are not caught off guard outside the classroom.",
                "ru": "Дизайн и доступность материала сегодня играют не менее важную роль. Крупные издательства регулярно отдают черновые макеты на тестирование в лаборатории айтрекинга, чтобы выяснить, где учащиеся запинаются или теряют фокус. Если таблица по грамматике кажется перегруженной, редакторы перестраивают страницу до тех пор, пока визуальная иерархия не станет интуитивной. Кроме того, все аудиотексты записываются актёрами с разными региональными акцентами, чтобы студенты не растерялись за пределами аудитории.",
            },
            {
                "en": "Even after launch, a digital edition is continuously being refined. Anonymous exercise statistics are collected each week, revealing which rules are misunderstood most often. Whenever a high error rate is detected, extra hints can be inserted overnight without waiting years for a second printing. In this sense, modern textbooks are no longer static objects; they are living systems shaped by the learners who use them.",
                "ru": "Даже после релиза цифровое издание непрерывно дорабатывается. Каждую неделю собирается обезличенная статистика упражнений, показывающая, какие правила чаще всего понимают неверно. Всякий раз, когда фиксируется высокий процент ошибок, дополнительные подсказки могут быть добавлены за одну ночь без многолетнего ожидания второго тиража. В этом смысле современные учебники больше не являются статичными объектами — это живые системы, формируемые самими учащимися.",
            },
        ],
        "key_words": [
            {"term": "corpus linguists", "ru": "корпусные лингвисты"},
            {"term": "have been replaced", "ru": "были заменены"},
            {"term": "have their draft layouts tested", "ru": "отдают черновые макеты на тестирование"},
            {"term": "caught off guard", "ru": "застать врасплох"},
            {"term": "is continuously being refined", "ru": "непрерывно дорабатывается"},
            {"term": "error rate", "ru": "процент ошибок"},
        ],
        "questions": [
            {
                "question": "В чём заключается главный сдвиг в создании современных учебников, описанный в статье?",
                "options": [
                    "Аудиозаписи теперь создаются исключительно синтезаторами речи.",
                    "Издательства полностью отказались от грамматических таблиц.",
                    "Все учебники стали печататься в два раза быстрее на бумаге.",
                    "Учебники превратились из статичных книг одного автора в гибкие системы, основанные на данных и тестировании.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Вся статья противопоставляет старый подход («a single grammarian», «static objects») новому — корпусному анализу, айтрекингу и постоянному обновлению цифровых изданий.",
            },
            {
                "question": "Зачем издательства записывают аудиодиалоги с разными региональными акцентами?",
                "options": [
                    "Чтобы студенты не терялись, столкнувшись с живой речью вне класса.",
                    "Чтобы снизить стоимость студийной записи.",
                    "Потому что один актёр не может озвучить весь учебник.",
                    "Чтобы проверить работу лабораторий айтрекинга.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Во втором абзаце указано: «so that students are not caught off guard outside the classroom».",
            },
            {
                "question": "Кто фактически проводит тестирование макетов в фразе «publishers regularly have their draft layouts tested by eye-tracking labs»?",
                "options": [
                    "Случайные прохожие на улице.",
                    "Сами авторы учебника.",
                    "Специализированные лаборатории айтрекинга по заказу издательств.",
                    "Редакторы, которые верстают таблицы.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Каузативная конструкция «have + object + V3» показывает, что субъект (publishers) организует выполнение услуги сторонними специалистами (eye-tracking labs).",
            },
        ],
    },
    "en_b2_gerund_infinitive": {
        "title": "Why We Stop Checking Our Phones—and Start Remembering More",
        "genre": "🎓 Статья",
        "cefr": "B2",
        "reading_time_min": 2,
        "intro_ru": "Статья о цифровой гигиене и памяти — особое внимание удели глаголам с разным значением для герундия и инфинитива (stop, remember, try, regret).",
        "paragraphs": [
            {
                "en": "Most of us remember promising ourselves that we would spend less time scrolling before bed, yet few people manage to keep that promise for more than a week. The problem rarely stems from a lack of willpower; rather, smartphones are deliberately designed to reward checking them every few minutes. When you stop reading a chapter just to glance at a notification, your brain pays a hidden switching cost, even if the interruption lasts only ten seconds.",
                "ru": "Большинство из нас помнит, как обещало себе меньше листать ленту перед сном, однако немногим удаётся сдержать это обещание дольше недели. Проблема редко связана с нехваткой силы воли; скорее, смартфоны намеренно устроены так, чтобы вознаграждать проверку экрана каждые несколько минут. Когда вы прерываете чтение главы, чтобы лишь мельком взглянуть на уведомление, мозг платит скрытую цену переключения, даже если пауза длится всего десять секунд.",
            },
            {
                "en": "Last semester, a group of students in Zurich decided to try leaving their phones in a different room during study sessions instead of simply turning them face down. At first, several participants admitted feeling restless and kept reaching for an empty desk. However, after trying this habit for ten days, they noticed something surprising: they stopped checking the clock every five minutes and began retaining complex material without needing to reread the same paragraph three times.",
                "ru": "В прошлом семестре группа студентов в Цюрихе решила попробовать оставлять телефоны в другой комнате во время учёбы, вместо того чтобы просто класть их экраном вниз. Поначалу несколько участников признавались, что чувствовали беспокойство и то и дело тянулись к пустому столу. Однако, испытав эту привычку в течение десяти дней, они заметили нечто удивительное: они перестали смотреть на часы каждые пять минут и начали усваивать сложный материал без необходимости перечитывать один и тот же абзац по три раза.",
            },
            {
                "en": "Of course, nobody needs to abandon technology altogether. Remember to switch off non-essential alerts before opening your laptop, and avoid keeping messaging apps open in a background tab while writing. If you try to multitask through a dense academic text, you will almost certainly regret wasting an entire evening with little to show for it. On the other hand, once you look forward to ninety minutes of unbroken focus, deep work stops feeling like a punishment and starts feeling genuinely calm.",
                "ru": "Разумеется, никому не нужно полностью отказываться от технологий. Не забывайте отключать неважные оповещения перед тем, как открыть ноутбук, и избегайте держать мессенджеры открытыми на фоновой вкладке во время письма. Если пытаться совмещать несколько дел, читая плотный академический текст, вы почти наверняка пожалеете, что потратили целый вечер почти впустую. С другой стороны, как только вы начинаете с удовольствием ждать девяноста минут непрерывного фокуса, глубокая работа перестаёт ощущаться наказанием и становится по-настоящему спокойной.",
            },
        ],
        "key_words": [
            {"term": "switching cost", "ru": "цена переключения внимания"},
            {"term": "face down", "ru": "экраном (лицом) вниз"},
            {"term": "retaining complex material", "ru": "усваивать/удерживать в памяти сложный материал"},
            {"term": "non-essential alerts", "ru": "второстепенные уведомления"},
            {"term": "with little to show for it", "ru": "почти без видимого результата"},
            {"term": "unbroken focus", "ru": "непрерывная концентрация"},
        ],
        "questions": [
            {
                "question": "Какую привычку протестировали студенты в Цюрихе?",
                "options": [
                    "Убирали телефоны в другую комнату во время учёбы вместо того, чтобы оставлять их на столе.",
                    "Заменили все ноутбуки бумажными учебниками.",
                    "Учились ровно по десять минут с частыми перерывами.",
                    "Полностью удалили все мессенджеры на один семестр.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Во втором абзаце сказано: «decided to try leaving their phones in a different room during study sessions instead of simply turning them face down.»",
            },
            {
                "question": "В чём разница смысла между «stop reading» (1-й абзац) и «stop ... to glance»?",
                "options": [
                    "Stop + to V относится к прошлому, а stop + V-ing — к будущему.",
                    "Stop + V-ing означает прекратить действие, а stop + to V — остановиться ради другого действия.",
                    "Разницы в значении нет, это просто стилистическое разнообразие.",
                    "Обе формы выражают запрет на использование смартфона.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В «stop reading ... just to glance» человек прекращает чтение (gerund) с целью взглянуть на уведомление (infinitive of purpose).",
            },
            {
                "question": "Что означает выражение «try leaving» (2-й абзац) по сравнению с «try to multitask» (3-й абзац)?",
                "options": [
                    "Try + V-ing всегда означает провал, а try + to V — успех.",
                    "Try + to V используется только в отрицательных предложениях.",
                    "Try + V-ing выражает сожаление о прошлом.",
                    "Try + V-ing означает «попробовать в качестве эксперимента», а try + to V — «прилагать усилия, пытаться сделать что-то сложное».",
                ],
                "correct_idx": 3,
                "explanation_ru": "Студенты экспериментально испытали метод (try leaving), тогда как совмещать дела с плотным текстом — это попытка выполнить трудную задачу (try to multitask).",
            },
        ],
    },
    "en_b2_relative_participle": {
        "title": "The Architects Designing Cooler Cities for a Warmer Century",
        "genre": "🔬 Научпоп",
        "cefr": "B2",
        "reading_time_min": 3,
        "intro_ru": "Материал об умной городской архитектуре — обрати внимание на определительные придаточные (whose, where, which) и причастные обороты (built in..., absorbing..., having studied...).",
        "paragraphs": [
            {
                "en": "Walk through almost any European city centre in late July, and you immediately feel the urban heat island effect—a phenomenon in which dark asphalt and dense concrete trap warmth long after sunset. Many post-war districts, which were designed primarily for rapid car traffic, leave almost no room for shade or natural ventilation. Now, a new generation of urban architects, whose work blends climate science with traditional craftsmanship, is rethinking how neighbourhoods breathe.",
                "ru": "Пройдитесь почти по любому европейскому центру города в конце июля — и вы сразу почувствуете эффект городского острова тепла: явление, при котором тёмный асфальт и плотный бетон удерживают жар ещё долго после заката. Многие послевоенные районы, которые проектировались в первую очередь ради быстрого автомобильного движения, почти не оставляют места для тени или естественной вентиляции. Сегодня новое поколение городских архитекторов, чья работа соединяет климатологию с традиционным ремеслом, переосмысливает то, как «дышат» кварталы.",
            },
            {
                "en": "Having studied historic courtyards across southern Spain and Austria, planners are reviving passive cooling strategies that require no electricity at all. Streets lined with mature deciduous trees can lower surface temperatures by up to ten degrees, while pale stone pavements reflect sunlight rather than absorbing it. In Vienna, several housing blocks built over the past decade feature green facades covered in climbing plants, turning bare walls into living air conditioners that also shelter urban birds.",
                "ru": "Изучив исторические внутренние дворики южной Испании и Австрии, градостроители возрождают стратегии пассивного охлаждения, которые вообще не требуют электричества. Улицы, обсаженные взрослыми лиственными деревьями, способны снижать температуру поверхности до десяти градусов, а светлая каменная брусчатка отражает солнечный свет, а не поглощает его. В Вене несколько жилых кварталов, построенных за последнее десятилетие, оснащены зелёными фасадами, увитыми вьющимися растениями, что превращает голые стены в живые кондиционеры, заодно дающие приют городским птицам.",
            },
            {
                "en": "Water plays an equally vital role in districts where space for large parks is scarce. Shallow reflective pools and misting squares, placed strategically along pedestrian corridors, cool the passing breeze before it enters nearby residential streets. Critics sometimes argue that these renovations cost more upfront than standard concrete plazas. Measured over thirty years, however, greener districts cut hospital admissions during heatwaves and sharply reduce air-conditioning bills—proving that thoughtful design pays for itself many times over.",
                "ru": "Вода играет столь же важную роль в районах, где мало места для больших парков. Неглубокие зеркальные бассейны и площади с водным туманом, грамотно расположенные вдоль пешеходных коридоров, охлаждают проходящий ветер ещё до того, как он попадает на соседние жилые улицы. Критики иногда утверждают, что такие реконструкции изначально обходятся дороже стандартных бетонных площадей. Однако в перспективе тридцати лет более зелёные кварталы сокращают число госпитализаций во время волн жары и резко снижают счета за кондиционирование, доказывая, что продуманный дизайн окупается многократно.",
            },
        ],
        "key_words": [
            {"term": "urban heat island", "ru": "городской остров тепла"},
            {"term": "passive cooling", "ru": "пассивное охлаждение"},
            {"term": "deciduous trees", "ru": "лиственные деревья"},
            {"term": "climbing plants", "ru": "вьющиеся растения"},
            {"term": "cost more upfront", "ru": "стоить дороже на старте"},
            {"term": "pays for itself", "ru": "окупает себя"},
        ],
        "questions": [
            {
                "question": "Какую основную идею отстаивает автор статьи?",
                "options": [
                    "Продуманные природные и архитектурные решения эффективно охлаждают города и окупаются в долгосрочной перспективе.",
                    "Зелёные фасады подходят только для пригородов, но не для плотных районов.",
                    "Единственный способ справиться с летней жарой — установить больше мощных кондиционеров.",
                    "Исторические здания в Испании и Австрии нужно снести ради новых парков.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Автор показывает эффективность пассивного охлаждения (деревья, светлый камень, зелёные фасады, вода) и в финале подчёркивает, что такой дизайн многократно окупается за 30 лет.",
            },
            {
                "question": "Как в тексте отвечают критикам, указывающим на высокую стартовую стоимость зелёных площадей?",
                "options": [
                    "Предлагается строить такие районы только за счёт туристических налогов.",
                    "Отмечается, что в тридцатилетней перспективе они снижают госпитализации в жару и расходы на кондиционирование.",
                    "Говорится, что жители сами оплачивают посадку деревьев.",
                    "Утверждается, что бетонные площади на самом деле стоят ещё дороже на старте.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В третьем абзаце прямо сказано: «Measured over thirty years, however, greener districts cut hospital admissions during heatwaves and sharply reduce air-conditioning bills».",
            },
            {
                "question": "Что выражает перфектный причастный оборот «Having studied historic courtyards...» в начале второго абзаца?",
                "options": [
                    "Что эти стратегии применяются только в Испании.",
                    "Что градостроители до сих пор никогда не видели исторических двориков.",
                    "Что изучение двориков было вынужденным и бесполезным.",
                    "Что изучение исторических двориков произошло раньше, чем градостроители начали возрождать эти стратегии.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Конструкция «Having + V3» (Perfect Participle) показывает завершённое предшествующее действие, которое послужило основой для главного действия.",
            },
        ],
    },
    "en_b2_conditionals": {
        "title": "What If Every Commuter Switched to Trains Tomorrow?",
        "genre": "💼 Кейс",
        "cefr": "B2",
        "reading_time_min": 3,
        "intro_ru": "Урбанистический мысленный эксперимент о транспорте — следи за Second, Third и Mixed Conditionals, а также союзами unless и provided that.",
        "paragraphs": [
            {
                "en": "Imagine that tomorrow morning, every driver in a mid-sized European region left their car keys at home and boarded a regional train instead. If half a million commuters switched overnight, the existing rail network would almost certainly grind to a halt by eight o'clock. Platforms would overflow, signalling systems would struggle with delays, and suburban feeder buses would lack the capacity to carry everyone to the stations. Good intentions alone cannot move a city unless the underlying infrastructure grows first.",
                "ru": "Представьте, что завтра утром каждый водитель в среднеразмерном европейском регионе оставил бы ключи от машины дома и сел вместо этого на региональный поезд. Если бы полмиллиона пассажиров пересели на поезда за одну ночь, существующая железнодорожная сеть почти наверняка встала бы уже к восьми часам. Платформы оказались бы переполнены, системы сигнализации не справились бы с задержками, а пригородным автобусам не хватило бы вместимости, чтобы довезти всех до станций. Одни лишь благие намерения не сдвинут город с места, если предварительно не разовьётся базовая инфраструктура.",
            },
            {
                "en": "Historians of transport often point out how decisively past budgets shape today's commute. If regional governments had not closed dozens of branch lines in the 1970s, thousands of rural towns would still be connected to fast rail today. Likewise, had urban planners invested earlier in seamless ticketing—one pass covering trams, trains, and shared bicycles—far fewer households would have bought a second car during the 2000s.",
                "ru": "Историки транспорта часто отмечают, насколько решительно прошлые бюджеты формируют сегодняшние поездки на работу. Если бы региональные правительства не закрыли десятки второстепенных веток в 1970-х годах, тысячи сельских городков до сих пор имели бы связь со скоростной железной дорогой. Точно так же, если бы градостроители раньше вложились в единую систему билетов — один проездной на трамваи, поезда и прокатные велосипеды, — гораздо меньше семей купили бы вторую машину в 2000-х.",
            },
            {
                "en": "Still, recent success stories in Austria and Switzerland prove that steady change works. Provided that trains run every fifteen minutes and arrive reliably on time, commuters gladly trade motorway stress for a quiet seat with Wi-Fi. You would not even need to ban private cars completely; if regional transit simply became the fastest and most predictable option, millions of drivers would make the switch on their own.",
                "ru": "И всё же недавние успешные примеры в Австрии и Швейцарии доказывают, что последовательные перемены работают. При условии, что поезда ходят каждые пятнадцать минут и стабильно прибывают по расписанию, пассажиры с радостью меняют стресс на автобане на спокойное сиденье с Wi-Fi. Не пришлось бы даже полностью запрещать личные автомобили: если бы региональный транспорт просто стал самым быстрым и предсказуемым вариантом, миллионы водителей пересели бы на него сами.",
            },
        ],
        "key_words": [
            {"term": "grind to a halt", "ru": "полностью остановиться, встать"},
            {"term": "underlying infrastructure", "ru": "базовая инфраструктура"},
            {"term": "branch lines", "ru": "второстепенные железнодорожные ветки"},
            {"term": "seamless ticketing", "ru": "единая бесшовная система билетов"},
            {"term": "provided that", "ru": "при условии, что"},
            {"term": "make the switch", "ru": "перейти, переключиться на другой вариант"},
        ],
        "questions": [
            {
                "question": "Что произойдёт, согласно первому абзацу, если все водители внезапно пересядут на поезда завтра утром?",
                "options": [
                    "Цены на билеты мгновенно упадут вдвое.",
                    "Пригородные автобусы станут ненужными.",
                    "Существующая сеть перегрузится и встанет из-за нехватки пропускной способности.",
                    "Пробки исчезнут, а поезда сразу начнут ходить быстрее.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Автор прямо пишет: «the existing rail network would almost certainly grind to a halt by eight o'clock», так как платформы и автобусы не рассчитаны на мгновенный наплыв.",
            },
            {
                "question": "Какое условие автор называет ключевым для того, чтобы водители добровольно выбирали поезда (3-й абзац)?",
                "options": [
                    "Частое, предсказуемое расписание и надёжная пунктуальность.",
                    "Бесплатный кофе в каждом вагоне.",
                    "Полный законодательный запрет личных автомобилей.",
                    "Строительство новых автобанов рядом со станциями.",
                ],
                "correct_idx": 0,
                "explanation_ru": "В третьем абзаце указано: «Provided that trains run every fifteen minutes and arrive reliably on time, commuters gladly trade motorway stress...»",
            },
            {
                "question": "Какой тип условного предложения использован в «If regional governments had not closed dozens of branch lines in the 1970s, thousands of rural towns would still be connected... today»?",
                "options": [
                    "Third Conditional (условие и следствие только в прошлом).",
                    "First Conditional (реальное будущее).",
                    "Zero Conditional (общеизвестный факт).",
                    "Mixed Conditional (нереальное условие в прошлом → следствие в настоящем).",
                ],
                "correct_idx": 3,
                "explanation_ru": "Условие относится к 1970-м (Past Perfect: had not closed), а результат — к сегодняшнему дню (would still be connected today): это классический Mixed Conditional.",
            },
        ],
    },
    "en_b2_connectors": {
        "title": "Digital Minimalism: Productivity Tool or Passing Trend?",
        "genre": "📰 Эссе",
        "cefr": "B2",
        "reading_time_min": 3,
        "intro_ru": "Эссе-размышление о цифровом минимализме — отмечай логические связки контраста, уступки и следствия (whereas, despite, nevertheless, consequently, furthermore).",
        "paragraphs": [
            {
                "en": "Over the past few years, 'digital minimalism' has moved from niche productivity blogs into mainstream conversation. Its supporters argue that deleting non-essential apps and downgrading to simpler devices restores mental clarity. Furthermore, several small-scale surveys suggest that people who intentionally limit daily screen time report lower anxiety and deeper sleep. Consequently, a growing number of students now experiment with phone-free weekends or minimalist home screens.",
                "ru": "За последние несколько лет «цифровой минимализм» перекочевал из нишевых блогов о продуктивности в массовое обсуждение. Его сторонники утверждают, что удаление лишних приложений и переход на более простые устройства возвращают ясность ума. Более того, несколько небольших опросов показывают, что люди, осознанно ограничивающие ежедневное экранное время, отмечают меньшую тревожность и более глубокий сон. Вследствие этого всё больше студентов экспериментируют с выходными без телефона или минималистичными экранами.",
            },
            {
                "en": "Nevertheless, critics point out that extreme unplugging is often a privilege rather than a practical universal solution. Whereas a freelance writer might easily disappear offline for three days, a hospital nurse, a delivery courier, or an international student coordinating housing and visas relies on constant mobile access. In spite of the romantic appeal of basic flip phones, modern civic life—from digital banking to university authentication codes—quietly assumes that everyone carries a smartphone.",
                "ru": "Тем не менее критики указывают, что радикальный отказ от сети нередко является привилегией, а не практичным универсальным решением. В то время как автор-фрилансер может спокойно пропасть из онлайна на три дня, медсестра в больнице, курьер доставки или иностранный студент, решающий вопросы с жильём и визой, зависят от постоянной мобильной связи. Несмотря на романтическую привлекательность простых кнопочных телефонов, современная жизнь — от онлайн-банкинга до университетских кодов подтверждения — молчаливо предполагает, что смартфон есть у каждого.",
            },
            {
                "en": "Even though total disconnection rarely lasts, the core philosophy behind digital minimalism remains remarkably useful. Rather than throwing away helpful tools, the real goal is to treat every app as an active choice instead of an automatic default. Despite the hype surrounding dramatic thirty-day detoxes, modest habits—such as muting group chats after nine p.m. and scheduling deliberate time for offline reading—tend to deliver far more lasting benefits.",
                "ru": "Хотя полный отказ от сети редко длится долго, главная философия цифрового минимализма остаётся на редкость полезной. Вместо того чтобы выбрасывать полезные инструменты, настоящая цель — относиться к каждому приложению как к осознанному выбору, а не к автоматической настройке по умолчанию. Несмотря на шумиху вокруг радикальных тридцатидневных детоксов, скромные привычки — например, отключение звука в групповых чатах после девяти вечера и выделение времени для чтения без интернета — обычно приносят куда более устойчивую пользу.",
            },
        ],
        "key_words": [
            {"term": "mental clarity", "ru": "ясность ума"},
            {"term": "consequently", "ru": "вследствие этого, следовательно"},
            {"term": "nevertheless", "ru": "тем не менее"},
            {"term": "in spite of", "ru": "несмотря на"},
            {"term": "automatic default", "ru": "автоматический вариант по умолчанию"},
            {"term": "lasting benefits", "ru": "устойчивая, долгосрочная польза"},
        ],
        "questions": [
            {
                "question": "Какую сбалансированную позицию занимает автор эссе?",
                "options": [
                    "Цифровой минимализм — абсолютно бесполезная мода без научных оснований.",
                    "Радикальный отказ от смартфонов непрактичен для многих, но осознанные умеренные ограничения действительно полезны.",
                    "Студентам следует полностью запретить пользоваться мобильным банкингом.",
                    "Все должны немедленно перейти на кнопочные телефоны ради здоровья.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В третьем абзаце автор синтезирует обе стороны: полный отказ редко работает, но осознанный выбор приложений и умеренные привычки дают устойчивый эффект.",
            },
            {
                "question": "Почему, согласно второму абзацу, многим людям трудно полностью отказаться от смартфона?",
                "options": [
                    "Современные сервисы (банкинг, коды аутентификации) и многие профессии требуют постоянного доступа к смартфону.",
                    "Без смартфона невозможно читать бумажные книги.",
                    "Операторы связи перестали поддерживать обычные звонки.",
                    "Кнопочные телефоны стоят дороже смартфонов.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Во втором абзаце упоминаются профессии (медсестра, курьер), иностранные студенты и повседневные сервисы вроде digital banking и university authentication codes.",
            },
            {
                "question": "Какую грамматическую особенность можно заметить в связках «Despite the hype...» и «Even though total disconnection rarely lasts...»?",
                "options": [
                    "Обе связки требуют после себя инфинитива с to.",
                    "Despite используется только в положительном контексте, а even though — только в отрицательном.",
                    "После despite стоит существительное (именная группа), а после even though — полное придаточное предложение с подлежащим и глаголом.",
                    "Despite выражает причину, а even though — следствие.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Это классическое правило B2: despite / in spite of + noun/V-ing («Despite the hype»), тогда как even though / although + subject + verb («Even though total disconnection rarely lasts»).",
            },
        ],
    },
    "en_b2_idioms": {
        "title": "Cutting Corners Almost Sunk Our Startup Launch",
        "genre": "💼 Кейс",
        "cefr": "B2",
        "reading_time_min": 2,
        "intro_ru": "Реалистичный бизнес-кейс из жизни небольшого IT-стартапа — следи за точным смыслом деловых идиом (cut corners, tip of the iceberg, bite the bullet, in the long run).",
        "paragraphs": [
            {
                "en": "Two weeks before launching our student budgeting app, our tiny team of four felt under immense pressure to beat a rival product to market. Hoping to save three days, we decided to cut corners on automated testing and skipped reviewing our payment code with a senior advisor. On launch morning, everything looked spotless for the first twenty minutes—until a wave of sign-ups caused the billing page to crash twice in a row.",
                "ru": "За две недели до запуска нашего студенческого приложения для учёта бюджета наша крошечная команда из четырёх человек ощущала огромное давление, желая обогнать конкурирующий продукт. Надеясь сэкономить три дня, мы решили схалтурить на автоматическом тестировании и пропустили проверку платёжного кода со старшим консультантом. Утром в день запуска первые двадцать минут всё выглядело безупречно — пока волна регистраций не обрушила страницу оплаты дважды подряд.",
            },
            {
                "en": "At first, we hoped it was just a minor server glitch, yet that crash turned out to be only the tip of the iceberg. Digging into the logs, we uncovered duplicate charges, broken password resets, and confusing error screens on older Android phones. For forty-eight hours, we burned the midnight oil to patch the worst bugs and answer angry emails personally. Eventually, our co-founder admitted that temporary fixes were not enough: we had to bite the bullet, pause new registrations for a week, and go back to the drawing board on our billing architecture.",
                "ru": "Поначалу мы надеялись, что это просто мелкий сбой сервера, но тот краш оказался лишь верхушкой айсберга. Погрузившись в логи, мы обнаружили двойные списания, сломанный сброс паролей и сбивающие с толку экраны ошибок на старых телефонах Android. Сорок восемь часов мы работали глубоко за полночь, латая самые критичные баги и лично отвечая на гневные письма. В конце концов наш сооснователь признал, что временных заплаток недостаточно: нужно стиснуть зубы, поставить новые регистрации на паузу на неделю и полностью переделать архитектуру биллинга с нуля.",
            },
            {
                "en": "Pausing publicly felt humiliating at the time, and we worried that users would never trust us again. Surprisingly, our honest apology email won back most early adopters. Taking that painful week to rebuild the foundation saved us months of firefighting in the long run. Whenever a tight deadline tempts our team today, someone simply smiles and reminds the room how expensive 'saving three days' really turned out to be.",
                "ru": "Публичная пауза в тот момент казалась унизительной, и мы боялись, что пользователи больше никогда нам не поверят. К нашему удивлению, честное письмо с извинениями вернуло большинство первых пользователей. Потратив ту болезненную неделю на перестройку фундамента, в долгосрочной перспективе мы сэкономили месяцы тушения пожаров. Всякий раз, когда жёсткий дедлайн сегодня искушает команду, кто-нибудь просто улыбается и напоминает, во сколько на самом деле обошлась та «экономия трёх дней».",
            },
        ],
        "key_words": [
            {"term": "cut corners", "ru": "срезать углы, сэкономить в ущерб качеству"},
            {"term": "the tip of the iceberg", "ru": "верхушка айсберга (малая видимая часть проблемы)"},
            {"term": "burned the midnight oil", "ru": "работать допоздна, засиживаться за полночь"},
            {"term": "bite the bullet", "ru": "стиснуть зубы и решиться на неприятный, но нужный шаг"},
            {"term": "back to the drawing board", "ru": "начать проектировать заново с чистого листа"},
            {"term": "in the long run", "ru": "в долгосрочной перспективе"},
        ],
        "questions": [
            {
                "question": "Какой главный урок извлекла команда стартапа из своего неудачного запуска?",
                "options": [
                    "Никогда не стоит писать пользователям письма с извинениями.",
                    "Попытка сэкономить время за счёт качества обходится гораздо дороже в будущем.",
                    "Нужно всегда запускать продукт позже всех конкурентов на год.",
                    "Небольшие команды из четырёх человек не способны создать платёжную систему.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Весь кейс строится вокруг иронии финальной фразы: попытка «сэкономить три дня» через отказ от тестов привела к срыву запуска и полной переделке.",
            },
            {
                "question": "Как первые пользователи отреагировали на честное письмо команды с извинениями и паузу в регистрациях?",
                "options": [
                    "Пользователи даже не заметили сбоя.",
                    "Конкуренты выкупили стартап на следующий день.",
                    "Большинство первых пользователей вернулось и сохранило доверие.",
                    "Все пользователи навсегда удалили приложение.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В третьем абзаце сказано: «Surprisingly, our honest apology email won back most early adopters.»",
            },
            {
                "question": "Что означает идиома «bite the bullet» в контексте второго абзаца?",
                "options": [
                    "Набраться решимости и пойти на трудное, но неизбежное решение.",
                    "Обвинить сторонний сервер в ошибке.",
                    "Тайно исправить ошибку, никому не рассказывая.",
                    "Отказаться от стартапа и закрыть компанию.",
                ],
                "correct_idx": 0,
                "explanation_ru": "«Bite the bullet» значит стиснуть зубы и принять неприятное, но необходимое решение — в данном случае публично остановить регистрации и переписать биллинг.",
            },
        ],
    },
    "en_lex_everyday_b2c1": {
        "title": "The Subtle Art of Living Well in a Shared Flat",
        "genre": "💬 История",
        "cefr": "B2",
        "reading_time_min": 2,
        "intro_ru": "Живая лексика повседневного общения уровня B2–C1 — обращай внимание на естественные фразовые глаголы и выражения (pull one's weight, iron out, put up with, set boundaries).",
        "paragraphs": [
            {
                "en": "Moving into a shared flat is often a student's first real crash course in diplomacy. At first, everything feels effortless: you split the rent, borrow olive oil from one another, and swap stories over late-night pasta. Yet once midterms arrive and everyone gets stressed, tiny irritations can quickly snowball. A sink piled high with unwashed pans or music blasting past midnight may seem trivial on its own, but left unspoken, clutter and noise quietly erode goodwill.",
                "ru": "Переезд в совместную квартиру нередко становится для студента первым настоящим ускоренным курсом дипломатии. Поначалу всё даётся легко: вы делите аренду, одалживаете друг у друга оливковое масло и обмениваетесь историями за поздней пастой. Но как только приходят промежуточные экзамены и все начинают нервничать, мелкие раздражители быстро растут как снежный ком. Раковина, заваленная немытыми сковородками, или музыка, гремящая за полночь, по отдельности кажутся пустяком, но если молчать, беспорядок и шум незаметно подтачивают доброжелательность.",
            },
            {
                "en": "In my third year, I lived with two flatmates who taught me how to iron out disagreements before they turned into passive-aggressive sticky notes on the fridge. During our very first week together, we sat down over tea to set clear boundaries about quiet hours, overnight guests, and shared groceries. Everyone agreed to pull their weight with weekly chores, rotating the bathroom and kitchen duties so nobody felt taken for granted.",
                "ru": "На третьем курсе я жил с двумя соседями, которые научили меня улаживать разногласия ещё до того, как они превратятся в пассивно-агрессивные записки на холодильнике. В самую первую неделю вместе мы сели за чаем, чтобы обозначить понятные границы насчёт тихих часов, гостей с ночёвкой и общих продуктов. Каждый согласился честно выполнять свою долю еженедельной уборки, по очереди меняясь ванной и кухней, чтобы никто не чувствовал, что его труд воспринимают как должное.",
            },
            {
                "en": "Of course, even the best house rules require a dose of flexibility. You occasionally have to put up with a flatmate rehearsing a presentation at dawn or leaving damp hiking boots in the hallway after a storm. Still, when you spare a thought for how your habits affect the people behind the next door, shared living stops being a compromise to endure and turns into a genuine support network.",
                "ru": "Конечно, даже самые лучшие правила общежития требуют доли гибкости. Иногда приходится мириться с тем, что сосед репетирует презентацию на рассвете или оставляет мокрые треккинговые ботинки в коридоре после ливня. И всё же, когда ты хотя бы на секунду задумываешься, как твои привычки влияют на людей за соседней дверью, совместная жизнь перестаёт быть компромиссом, который нужно перетерпеть, и превращается в настоящую сеть поддержки.",
            },
        ],
        "key_words": [
            {"term": "iron out disagreements", "ru": "улаживать разногласия"},
            {"term": "set clear boundaries", "ru": "установить чёткие границы"},
            {"term": "pull their weight", "ru": "честно выполнять свою долю работы"},
            {"term": "taken for granted", "ru": "воспринимаемый как должное"},
            {"term": "put up with", "ru": "мириться с чем-либо"},
            {"term": "spare a thought for", "ru": "подумать о ком-то, проявить участие"},
        ],
        "questions": [
            {
                "question": "Что, по мнению автора, помогает избежать конфликтов в совместной квартире?",
                "options": [
                    "Оставлять подробные записки с замечаниями на холодильнике.",
                    "Полностью запретить любые визиты гостей в течение семестра.",
                    "Никогда не готовить на кухне в одно время с соседями.",
                    "Заранее обсудить правила, честно делить уборку и сохранять взаимную гибкость.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором и третьем абзацах автор выделяет заранее оговорённые границы, справедливое распределение дел и разумную гибкость.",
            },
            {
                "question": "Когда мелкие бытовые раздражители обычно начинают перерастать в конфликт (1-й абзац)?",
                "options": [
                    "В самую первую неделю после переезда.",
                    "Во время промежуточных экзаменов, когда у всех растёт стресс, а проблемы замалчиваются.",
                    "Сразу после того, как кто-то покупает оливковое масло.",
                    "Во время летних каникул, когда квартира пустует.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В первом абзаце говорится: «once midterms arrive and everyone gets stressed, tiny irritations can quickly snowball... left unspoken, clutter and noise quietly erode goodwill.»",
            },
            {
                "question": "Что означает выражение «pull their weight» во втором абзаце?",
                "options": [
                    "Платить больше всех за аренду квартиры.",
                    "Заниматься спортом в общей гостиной.",
                    "Выполнять свою справедливую долю общих обязанностей.",
                    "Помогать соседям носить тяжёлые сумки из магазина.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Идиома «pull one's weight» означает вносить свой справедливый вклад в общее дело — здесь речь идёт о еженедельной уборке.",
            },
        ],
    },
    "en_lex_study_life": {
        "title": "From Cramming to Spaced Practice: Rethinking Exam Week",
        "genre": "🎓 Статья",
        "cefr": "B2",
        "reading_time_min": 2,
        "intro_ru": "Академическая и студенческая лексика для жизни в вузе — обрати внимание на выражения pull an all-nighter, syllabus, fall behind, catch up on, office hours и retention.",
        "paragraphs": [
            {
                "en": "Every January, university libraries turn into strange nocturnal villages. Pale students huddle behind towers of highlighters and energy drinks, determined to pull an all-nighter before a morning exam. I used to treat that ritual as a badge of honour—until a dismal grade in linear algebra forced me to admit that cramming creates the illusion of mastery rather than real understanding. By lunchtime the next day, half the formulas I had furiously memorised had already evaporated.",
                "ru": "Каждый январь университетские библиотеки превращаются в странные ночные поселения. Бледные студенты ютятся за башнями маркеров и энергетиков, решив не спать всю ночь перед утренним экзаменом. Раньше я относился к этому ритуалу как к знаку доблести — пока провальная оценка по линейной алгебре не заставила признать, что зубрёжка в последний момент создаёт иллюзию владения темой, а не настоящее понимание. К обеду следующего дня половина формул, которые я яростно заучивал, уже выветрилась.",
            },
            {
                "en": "The following term, I tried a far less dramatic system. During week one, I printed every course syllabus and mapped major deadlines onto a single wall calendar. Instead of letting lecture notes pile up until December, I spent twenty minutes each Friday turning key definitions into brief self-test questions. Whenever a tricky week caused me to fall behind, I booked a ten-minute slot during my professor's office hours to clarify gaps immediately rather than waiting until the syllabus snowballed.",
                "ru": "В следующем семестре я попробовал куда менее драматичную систему. На первой неделе я распечатал учебную программу каждого курса и нанёс все крупные дедлайны на один настенный календарь. Вместо того чтобы давать конспектам лекций копиться до декабря, каждую пятницу я тратил двадцать минут, превращая ключевые определения в короткие вопросы для самопроверки. А когда сложная неделя заставляла меня отстать от графика, я записывался на десятиминутный слот в приёмные часы преподавателя, чтобы сразу закрыть пробелы, не дожидаясь, пока долг по программе вырастет как снежный ком.",
            },
            {
                "en": "Cognitive science backs this up completely: active recall paired with spaced repetition dramatically boosts long-term retention compared with passive rereading. Even better, you never face that terrifying Sunday night trying to catch up on six weeks of slides in eight hours. Exam week still demands effort, of course, but walking into the lecture hall well rested—and actually recognising the ideas behind the questions—feels infinitely better than surviving on caffeine alone.",
                "ru": "Когнитивная наука полностью подтверждает это: активное припоминание в паре с интервальным повторением резко повышает долгосрочное запоминание по сравнению с пассивным перечитыванием. Более того, больше не приходится сталкиваться с тем ужасным воскресным вечером, когда нужно за восемь часов наверстать шесть недель слайдов. Экзаменационная неделя, конечно, всё равно требует усилий, но заходить в аудиторию выспавшимся — и по-настоящему понимать идеи за вопросами — ощущается неизмеримо лучше, чем держаться на одном кофеине.",
            },
        ],
        "key_words": [
            {"term": "pull an all-nighter", "ru": "просидеть за учёбой всю ночь без сна"},
            {"term": "syllabus", "ru": "учебная программа курса"},
            {"term": "fall behind", "ru": "отстать от графика учёбы"},
            {"term": "office hours", "ru": "приёмные часы преподавателя"},
            {"term": "long-term retention", "ru": "долгосрочное удержание в памяти"},
            {"term": "catch up on", "ru": "наверстать пропущенный материал"},
        ],
        "questions": [
            {
                "question": "Что заставило автора отказаться от ночной зубрёжки перед экзаменами?",
                "options": [
                    "Запрет преподавателя пить энергетики в аудитории.",
                    "Плохая оценка по линейной алгебре и осознание, что зазубренные формулы быстро забываются.",
                    "Совет друга полностью отказаться от конспектов лекций.",
                    "Библиотека перестала работать круглосуточно.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В первом абзаце автор пишет: «a dismal grade in linear algebra forced me to admit that cramming creates the illusion of mastery... half the formulas... had already evaporated.»",
            },
            {
                "question": "Как автор поступал во втором семестре, если начинал отставать по какому-то курсу?",
                "options": [
                    "Откладывал сложные темы до декабря.",
                    "Перечитывал учебник всю ночь по воскресеньям.",
                    "Записывался на короткую консультацию в приёмные часы преподавателя, чтобы сразу разобрать пробелы.",
                    "Пропускал лекции, чтобы переписать слайды дома.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Во втором абзаце указано: «Whenever a tricky week caused me to fall behind, I booked a ten-minute slot during my professor's office hours to clarify gaps immediately».",
            },
            {
                "question": "Что означает слово «cramming» в контексте первого абзаца?",
                "options": [
                    "Лихорадочное зазубривание большого объёма материала в последний момент перед экзаменом.",
                    "Совместная подготовка с одногруппниками в библиотеке.",
                    "Регулярное повторение материала маленькими порциями.",
                    "Составление календаря дедлайнов в начале семестра.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Контекст ночной подготовки перед утренним экзаменом («pull an all-nighter», «furiously memorised») точно раскрывает значение cramming — «зубрёжка в последний момент».",
            },
        ],
    },
    # =========================================================================
    # C1 (6 units)
    # =========================================================================
    "en_c1_inversion": {
        "title": "Rarely Has Quiet Attention Been Worth So Much",
        "genre": "📰 Эссе",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Аналитическое эссе об экономике внимания — замечай эмфатическую инверсию после отрицательных и ограничительных наречий (Rarely have..., Not only does..., Little did..., Only when...).",
        "paragraphs": [
            {
                "en": "Never before in human history has information been so abundant, yet rarely has sustained, uninterrupted attention felt so scarce. Within seconds of waking, millions of professionals are swept into a torrent of headlines, metrics, and urgent pings. Not only does this constant stream fragment our working day, but it also quietly trains the mind to expect instant novelty. Seldom do we sit with a complex question for half an hour without reaching for an algorithm to summarise it for us.",
                "ru": "Никогда прежде в истории человечества информация не была столь изобильной, и всё же редко когда устойчивое, непрерывное внимание ощущалось таким дефицитным. В считанные секунды после пробуждения миллионы специалистов оказываются втянуты в поток заголовков, метрик и срочных уведомлений. Этот постоянный поток не только дробит наш рабочий день, но и незаметно приучает разум ждать мгновенной новизны. Редко когда мы остаёмся наедине со сложным вопросом хотя бы на полчаса, не потянувшись к алгоритму с просьбой кратко его пересказать.",
            },
            {
                "en": "Little did the pioneers of the early web anticipate how fiercely platforms would compete for every spare second of human focus. Under no circumstances were early browsers meant to become casinos of variable rewards; their original purpose was simply to connect research papers across laboratories. Only when advertising models began measuring success purely in minutes spent on screen did distraction evolve into an industrial business model.",
                "ru": "Едва ли первопроходцы раннего интернета предвидели, сколь ожесточённо платформы будут конкурировать за каждую свободную секунду человеческого внимания. Ни при каких обстоятельствах ранние браузеры не задумывались как казино с непредсказуемыми наградами; их первоначальной задачей было просто связывать научные статьи между лабораториями. Лишь когда рекламные модели стали измерять успех исключительно минутами, проведёнными у экрана, отвлечение превратилось в индустриальную бизнес-модель.",
            },
            {
                "en": "Fortunately, a quiet counter-movement is gaining momentum in universities and engineering teams alike. No sooner do teams introduce protected 'deep-work mornings' with notifications silenced than output quality rises noticeably. Not until people experience an unhurried two-hour block of genuine concentration do they realise how exhausted fragmented work had made them. In a world saturated with automated noise, the ability to think slowly and deeply may soon become our rarest competitive advantage.",
                "ru": "К счастью, в университетах и инженерных командах набирает силу тихое контрдвижение. Стоит командам ввести защищённые «утра глубокой работы» с отключёнными уведомлениями, как качество результатов заметно возрастает. Только испытав неспешный двухчасовой отрезок подлинной концентрации, люди осознают, насколько сильно их изматывала фрагментированная работа. В мире, перенасыщенном автоматическим шумом, способность думать медленно и глубоко вскоре может стать нашим самым редким конкурентным преимуществом.",
            },
        ],
        "key_words": [
            {"term": "rarely has", "ru": "редко когда... (инверсия)"},
            {"term": "not only does", "ru": "не только... (инверсия)"},
            {"term": "little did", "ru": "едва ли... (инверсия)"},
            {"term": "under no circumstances", "ru": "ни при каких обстоятельствах"},
            {"term": "no sooner do", "ru": "не успевают... как (едва...)"},
            {"term": "competitive advantage", "ru": "конкурентное преимущество"},
        ],
        "questions": [
            {
                "question": "В чём, согласно второму абзацу, заключается исторический поворот, превративший отвлечение внимания в бизнес-модель?",
                "options": [
                    "Отказ инженеров от использования браузеров для научных статей.",
                    "Переход рекламных моделей к измерению успеха исключительно по времени, проведённому у экрана.",
                    "Появление первых университетских лабораторий в Европе.",
                    "Появление алгоритмов краткого пересказа новостей.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Во втором абзаце прямо сказано: «Only when advertising models began measuring success purely in minutes spent on screen did distraction evolve into an industrial business model.»",
            },
            {
                "question": "Какой эффект отмечают команды, внедряющие защищённые «утра глубокой работы»?",
                "options": [
                    "Рабочий день приходится продлевать на два часа вечером.",
                    "Команды полностью отказываются от цифровых инструментов.",
                    "Сотрудники начинают пропускать важные сообщения клиентов.",
                    "Заметно повышается качество результатов, а люди осознают усталость от фрагментированной работы.",
                ],
                "correct_idx": 3,
                "explanation_ru": "В третьем абзаце указано: «No sooner do teams introduce protected 'deep-work mornings'... than output quality rises noticeably».",
            },
            {
                "question": "В какой части предложения «Not until people experience an unhurried two-hour block... do they realise...» происходит инверсия и почему?",
                "options": [
                    "Инверсии здесь нет, это обычный вопросительный порядок слов.",
                    "В придаточном предложении после слова until.",
                    "В главном предложении («do they realise»), потому что с Not until / Only when инверсия всегда переносится в главную часть.",
                    "В обеих частях предложения одновременно.",
                ],
                "correct_idx": 2,
                "explanation_ru": "После сложных ограничительных союзов с придаточным (Not until..., Only when...) вспомогательный глагол выносится перед подлежащим именно в главной части («do they realise»).",
            },
        ],
    },
    "en_c1_cleft_emphasis": {
        "title": "It Is Friction, Not Convenience, That Makes Craft Memorable",
        "genre": "📰 Эссе",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Эссе о ценности усилий и мастерства в эпоху «одного клика» — обрати внимание на расщеплённые предложения (It is... that..., What truly... is..., All that...) и эмфатическое do/did.",
        "paragraphs": [
            {
                "en": "Modern product design worships frictionless convenience: one-tap checkouts, auto-generated replies, and meals delivered before we even finish choosing a film. Yet what truly lingers in our memory is rarely the moment everything happened effortlessly. It is the slight resistance—the hand-shaped ceramic mug, the steep hike before an Alpine view, the difficult paragraph rewritten five times—that gives an experience weight and permanence.",
                "ru": "Современный продуктовый дизайн преклоняется перед удобством без малейшего трения: оплата в одно касание, автосгенерированные ответы и еда, доставленная ещё до того, как мы успели выбрать фильм. И всё же в нашей памяти редко задерживается момент, когда всё далось без усилий. Именно лёгкое сопротивление — вылепленная вручную керамическая кружка, крутой подъём перед альпийской панорамой, трудный абзац, переписанный пять раз — придаёт опыту вес и долговечность.",
            },
            {
                "en": "Consider how people learn a musical instrument or a foreign language. What distinguishes fluent speakers from eternal beginners is not access to a secret app, nor is it an innate genetic gift. Rather, it was daily engagement with awkward mistakes and slow retrieval that forged lasting neural pathways. When a learning tool removes every ounce of productive struggle, it does make the session feel smoother—but it strips away the very mechanism by which deep mastery develops.",
                "ru": "Подумайте о том, как люди осваивают музыкальный инструмент или иностранный язык. То, что отличает свободно говорящих от вечных новичков, — это не доступ к секретному приложению и не врождённый генетический дар. Скорее, именно ежедневная работа с неловкими ошибками и медленным припоминанием сформировала прочные нейронные связи. Когда учебный инструмент убирает каждую каплю продуктивного усилия, он действительно делает занятие более гладким — но лишает его самого механизма, за счёт которого формируется глубокое мастерство.",
            },
            {
                "en": "Of course, unnecessary bureaucracy and broken interfaces deserve no praise; nobody misses waiting three hours for a stamped paper form. All that thoughtful designers need to ask is which friction is wasteful and which friction is meaningful. It is when we actively participate in shaping something—a meal, a conversation, a piece of code—that pride and satisfaction take root. Convenience saves us minutes, but craft is what makes those minutes worth remembering.",
                "ru": "Разумеется, лишняя бюрократия и сломанные интерфейсы не заслуживают похвалы; никто не скучает по трёхчасовому ожиданию бумажной справки со штампом. Всё, о чём нужно спросить вдумчивым дизайнерам, — какое трение бессмысленно, а какое наполнено смыслом. Именно тогда, когда мы активно участвуем в создании чего-то — блюда, беседы, фрагмента кода — пускают корни гордость и удовлетворение. Удобство экономит нам минуты, но именно мастерство делает эти минуты достойными памяти.",
            },
        ],
        "key_words": [
            {"term": "frictionless convenience", "ru": "удобство без малейшего трения"},
            {"term": "lingers in our memory", "ru": "надолго остаётся в памяти"},
            {"term": "productive struggle", "ru": "продуктивное усилие / преодоление"},
            {"term": "strips away", "ru": "лишает, срывает, убирает"},
            {"term": "all that", "ru": "всё, что (эмфатическая конструкция)"},
            {"term": "take root", "ru": "пустить корни, укорениться"},
        ],
        "questions": [
            {
                "question": "Какую главную мысль проводит автор на протяжении всего эссе?",
                "options": [
                    "Удобство экономит время, но именно осмысленное усилие и вовлечённость создают мастерство и памятный опыт.",
                    "Технологии доставки еды и оплаты в один клик следует запретить.",
                    "Иностранные языки можно выучить только благодаря врождённым способностям.",
                    "Любое неудобство, включая бюрократию, полезно для человеческого характера.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Автор чётко разделяет бессмысленное трение (бюрократия) и осмысленное усилие («productive struggle», «craft»), подчёркивая, что именно последнее создаёт глубину и мастерство.",
            },
            {
                "question": "Почему, согласно второму абзацу, чрезмерно «гладкий» учебный инструмент может навредить обучению?",
                "options": [
                    "Он не работает без стабильного интернета.",
                    "Он заставляет учеников переписывать один и тот же абзац пять раз.",
                    "Он убирает продуктивное усилие и припоминание, за счёт которых формируются прочные нейронные связи.",
                    "Он стоит слишком дорого для большинства студентов.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Во втором абзаце указано: «When a learning tool removes every ounce of productive struggle... it strips away the very mechanism by which deep mastery develops.»",
            },
            {
                "question": "Зачем автор использует вспомогательный глагол «does» в утвердительном предложении «it does make the session feel smoother»?",
                "options": [
                    "Чтобы превратить предложение в скрытый вопрос.",
                    "Чтобы сделать уступительное усиление («действительно делает») перед последующим контрастом «but...».",
                    "Чтобы показать, что действие происходило в прошлом.",
                    "Потому что глагол make нельзя употреблять без does в Present Simple.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Эмфатическое «does make» подчёркивает признание плюса («действительно делает занятие более гладким»), усиливая контраст со следующей частью через «but».",
            },
        ],
    },
    "en_c1_reported_hedging": {
        "title": "What Sleep Researchers Actually Claim About Late-Night Study",
        "genre": "🔬 Научпоп",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Научный обзор о сне и консолидации памяти — обращай внимание на академические глаголы передачи речи (contend, maintain, concede) и осторожную аргументацию (hedging: tends to, appears to, may well).",
        "paragraphs": [
            {
                "en": "Popular headlines routinely declare that studying after midnight destroys memory, yet neuroscientists themselves tend to phrase their findings far more cautiously. In a recent meta-analysis, researchers at the University of Basel reported that total sleep duration appears to matter considerably more than the exact hour at which a student closes a textbook. While early-morning learners often maintain that dawn is ideal for analytical tasks, chronobiologists contend that individual circadian rhythms vary widely across young adults.",
                "ru": "Популярные заголовки то и дело заявляют, что учёба после полуночи разрушает память, однако сами нейробиологи склонны формулировать свои выводы гораздо осторожнее. В недавнем метаанализе исследователи из Базельского университета сообщили, что общая продолжительность сна, по-видимому, имеет значительно большее значение, чем точный час, когда студент закрывает учебник. Хотя «жаворонки» часто утверждают, что рассвет идеален для аналитических задач, хронобиологи настаивают, что индивидуальные циркадные ритмы у молодых людей сильно различаются.",
            },
            {
                "en": "Where specialists largely agree, however, is on the cost of sacrificing sleep altogether. It is widely argued that deep slow-wave sleep plays a pivotal role in transferring fragile daytime memories into stable long-term storage. Several longitudinal studies suggest that students who routinely sleep fewer than six hours may well overestimate their exam readiness, partly because sleep deprivation impairs self-monitoring before it visibly slows simple reaction times.",
                "ru": "Однако в чём специалисты в основном сходятся, так это в цене полного отказа от сна. Широко распространено мнение, что глубокий медленноволновый сон играет ключевую роль в переносе хрупких дневных воспоминаний в устойчивое долговременное хранилище. Несколько лонгитюдных исследований указывают на то, что студенты, регулярно спящие менее шести часов, вполне могут переоценивать свою готовность к экзамену — отчасти потому, что недосып нарушает самоконтроль ещё до того, как заметно замедляет простую скорость реакции.",
            },
            {
                "en": "Critics of strict sleep prescriptions concede that real university timetables rarely accommodate late chronotypes, forcing night owls into eight-o'clock seminars. Even so, most clinicians caution against treating caffeine as a reliable substitute for recovery. Roughly speaking, reviewing tough concepts briefly in the evening—provided it is followed by a full seven or eight hours of uninterrupted rest—seems to support consolidation rather than hinder it. The evidence, in short, is arguably less about being an early bird and more about protecting regular, sufficient sleep.",
                "ru": "Критики строгих предписаний о режиме сна признают, что реальное университетское расписание редко подстраивается под поздние хронотипы, вынуждая «сов» приходить на восьмичасовые семинары. Тем не менее большинство клиницистов предостерегают от того, чтобы считать кофеин надёжной заменой восстановлению. Грубо говоря, краткое повторение сложных понятий вечером — при условии последующих полноценных семи-восьми часов непрерывного отдыха — по-видимому, скорее помогает консолидации памяти, чем мешает ей. Короче говоря, данные, пожалуй, свидетельствуют не столько в пользу раннего подъёма, сколько в пользу защиты регулярного и достаточного сна.",
            },
        ],
        "key_words": [
            {"term": "tend to phrase", "ru": "склонны формулировать"},
            {"term": "chronobiologists contend", "ru": "хронобиологи утверждают / отстаивают точку зрения"},
            {"term": "it is widely argued", "ru": "широко распространено мнение, что"},
            {"term": "may well overestimate", "ru": "вполне могут переоценивать"},
            {"term": "concede that", "ru": "признают (уступая аргументу), что"},
            {"term": "arguably", "ru": "пожалуй, можно утверждать, что"},
        ],
        "questions": [
            {
                "question": "К какому основному выводу приходят учёные, упомянутые в статье?",
                "options": [
                    "Учёба после 22:00 гарантированно стирает изученный материал.",
                    "Всем университетам следует отменить любые лекции после обеда.",
                    "Кофеин полностью компенсирует потерю глубокого сна перед экзаменом.",
                    "Ключевым фактором для памяти является достаточная и регулярная продолжительность сна, а не строго ранний подъём.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Как в первом, так и в финальном абзаце подчёркивается: решающее значение имеет общая достаточная длительность регулярного сна, а не статус «жаворонка».",
            },
            {
                "question": "Почему студенты, спящие меньше шести часов, склонны переоценивать свою готовность к экзамену (2-й абзац)?",
                "options": [
                    "Потому что их экзамены проходят слишком поздно вечером.",
                    "Потому что глубокий сон мешает кратковременной памяти.",
                    "Потому что недосып ухудшает способность к самоконтролю ещё раньше, чем замедляет простые реакции.",
                    "Потому что они тратят больше часов на повторение конспектов.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Во втором абзаце прямо сказано: «partly because sleep deprivation impairs self-monitoring before it visibly slows simple reaction times.»",
            },
            {
                "question": "Зачем в академическом тексте используются выражения «appears to matter», «may well overestimate» и «seems to support»?",
                "options": [
                    "Для академического смягчения (hedging) — чтобы избежать категоричных преувеличений и точно отразить степень доказанности.",
                    "Чтобы показать, что авторы не читали оригинальные исследования.",
                    "Чтобы придать тексту разговорный, неформальный стиль.",
                    "Чтобы скрыть противоречия между хронобиологами.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Hedging — ключевой приём академического C1: он позволяет формулировать выводы точно и ответственно, не делая абсолютных заявлений там, где данные носят вероятностный характер.",
            },
        ],
    },
    "en_c1_idioms_collocations": {
        "title": "Navigating Uncharted Waters in a Post-Hype Tech Market",
        "genre": "💼 Кейс",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Аналитический кейс о технологическом рынке после волны хайпа — обращай внимание на точные коллокации и идиомы C1 (uncharted waters, bear the brunt of, hold sway, strike a delicate balance).",
        "paragraphs": [
            {
                "en": "When venture capital flowed freely three years ago, ambitious promises often held sway over measurable revenue. Founders could raise millions on a polished slide deck alone, while cautious voices warning about unit economics were dismissed as outdated. Today, however, software firms find themselves navigating uncharted waters. With borrowing costs higher and enterprise buyers scrutinising every renewal, companies that built bloated teams without durable products are bearing the brunt of the market correction.",
                "ru": "Когда три года назад венчурный капитал тёк рекой, амбициозные обещания нередко брали верх над измеримой выручкой. Основатели могли привлекать миллионы на одной лишь отполированной презентации, а осторожные голоса, предупреждавшие о юнит-экономике, отметались как устаревшие. Однако сегодня софтверные компании оказались в неизведанных водах. При более высокой стоимости заимствований и корпоративных клиентах, придирчиво проверяющих каждое продление контракта, основной удар рыночной коррекции принимают на себя компании, раздувшие штат без устойчивого продукта.",
            },
            {
                "en": "Recent quarterly reports shed light on a quieter story unfolding beneath the layoffs: focused mid-sized teams are quietly thriving. Rather than chasing every passing buzzword, these leaders have had to strike a delicate balance between disciplined cost control and long-term research investment. For newly promoted product managers, adapting to this slower, evidence-driven climate has involved a steep learning curve, requiring far deeper conversations with existing customers than during the boom years.",
                "ru": "Недавние квартальные отчёты проливают свет на более тихую историю, разворачивающуюся под слоем новостей о сокращениях: сфокусированные команды среднего размера спокойно процветают. Вместо того чтобы гнаться за каждым модным словом, их руководителям пришлось найти тонкий баланс между жёстким контролем издержек и долгосрочными вложениями в исследования. Для недавно повышенных продакт-менеджеров адаптация к этому более спокойному, опирающемуся на факты климату обернулась крутой кривой обучения, потребовав куда более глубоких бесед с текущими клиентами, чем в годы бума.",
            },
            {
                "en": "Seasoned analysts argue that this cooling period, painful as it may be, could ultimately leave the ecosystem healthier. When easy money stops masking weak execution, genuine engineering quality and reliable customer support come back to the fore. The firms that emerge strongest over the next five years will probably not be the loudest pitch-makers, but those that quietly solved unglamorous problems while the hype cycle ran its course.",
                "ru": "Опытные аналитики утверждают, что этот период охлаждения, сколь бы болезненным он ни был, в конечном счёте может сделать экосистему здоровее. Когда лёгкие деньги перестают маскировать слабое исполнение, на первый план возвращаются подлинное инженерное качество и надёжная поддержка клиентов. Компаниями, которые выйдут из этого периода сильнейшими в ближайшие пять лет, вероятно, окажутся не самые громкие мастера питчей, а те, кто тихо решал неброские задачи, пока цикл хайпа сходил на нет.",
            },
        ],
        "key_words": [
            {"term": "held sway over", "ru": "преобладали над, имели решающее влияние"},
            {"term": "navigating uncharted waters", "ru": "действовать в неизведанных условиях"},
            {"term": "bearing the brunt of", "ru": "принимать на себя основной удар"},
            {"term": "shed light on", "ru": "пролить свет на, прояснить"},
            {"term": "strike a delicate balance", "ru": "найти тонкий баланс"},
            {"term": "steep learning curve", "ru": "крутая кривая обучения (быстрое освоение сложного)"},
        ],
        "questions": [
            {
                "question": "Какие компании, согласно статье, сейчас наиболее успешно проходят через коррекцию технологического рынка?",
                "options": [
                    "Компании, отказавшиеся от квартальной отчётности.",
                    "Крупнейшие корпорации, полностью остановившие разработку новых продуктов.",
                    "Стартапы, которые продолжают привлекать деньги на одних презентациях.",
                    "Сфокусированные команды среднего размера, сочетающие контроль расходов с инвестициями в исследования и диалогом с клиентами.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце указано: «focused mid-sized teams are quietly thriving», благодаря балансу контроля расходов, долгосрочных исследований и глубокого общения с клиентами.",
            },
            {
                "question": "Почему, по мнению опытных аналитиков (3-й абзац), период охлаждения может в итоге пойти индустрии на пользу?",
                "options": [
                    "Потому что без «лёгких денег» на первый план возвращаются реальное инженерное качество и надёжная поддержка.",
                    "Потому что процентные ставки немедленно вернутся к нулю.",
                    "Потому что исчезнут все корпоративные клиенты.",
                    "Потому что продакт-менеджерам больше не нужно общаться с пользователями.",
                ],
                "correct_idx": 0,
                "explanation_ru": "В третьем абзаце говорится: «When easy money stops masking weak execution, genuine engineering quality and reliable customer support come back to the fore.»",
            },
            {
                "question": "Что означает коллокация «bearing the brunt of the market correction» в первом абзаце?",
                "options": [
                    "Успешно предсказывать будущие кризисы.",
                    "Принимать на себя главный, самый тяжёлый удар последствий.",
                    "Перекладывать расходы на новых инвесторов.",
                    "Получать наибольшую прибыль от рыночных перемен.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Устойчивая коллокация «bear the brunt of something» означает «принять на себя основную тяжесть / главный удар» негативного события.",
            },
        ],
    },
    "en_lex_career_it": {
        "title": "Why Senior Engineers Spend Half Their Week Reading, Not Coding",
        "genre": "💼 Кейс",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Профессиональная лексика IT-индустрии и карьерного роста — отмечай термины technical debt, scalability, onboarding, code review, bottleneck и trade-off.",
        "paragraphs": [
            {
                "en": "Junior developers are often surprised when they shadow a staff or senior engineer for a full week. Instead of typing fresh algorithms nonstop, experienced engineers spend a remarkable share of their hours reading design documents, writing thorough code reviews, and diagnosing subtle bottlenecks in production logs. At scale, writing new lines of code is cheap; maintaining and evolving an entire codebase cleanly over five years is where real engineering judgment is tested.",
                "ru": "Начинающие разработчики часто удивляются, проведя целую неделю рядом со старшим или ведущим инженером. Вместо того чтобы без остановки писать свежие алгоритмы, опытные инженеры тратят поразительную долю времени на чтение проектных документов, написание вдумчивых код-ревью и диагностику неочевидных узких мест в продакшен-логах. На больших масштабах написать новые строчки кода недорого; настоящее инженерное чутье проверяется тем, насколько чисто удаётся поддерживать и развивать кодовую базу на протяжении пяти лет.",
            },
            {
                "en": "Every architectural choice involves a deliberate trade-off. Opting for a quick workaround today might help a squad hit its quarterly deliverables, yet unchecked shortcuts quietly accumulate as technical debt. Left unmanaged, that debt slows down onboarding so severely that a talented new hire may need three months just to ship a modest feature safely. Senior engineers therefore act as translators between product managers eager for speed and infrastructure teams guarding long-term scalability.",
                "ru": "Каждое архитектурное решение предполагает осознанный компромисс. Выбор быстрого обходного решения сегодня может помочь команде выполнить квартальные цели, но бесконтрольные упрощения незаметно накапливаются в виде технического долга. Если им не управлять, этот долг настолько замедляет адаптацию новых сотрудников, что талантливому новичку может понадобиться три месяца лишь на то, чтобы безопасно выкатить скромную функцию. Поэтому старшие инженеры выступают переводчиками между продакт-менеджерами, стремящимися к скорости, и инфраструктурными командами, оберегающими долгосрочную масштабируемость.",
            },
            {
                "en": "Equally vital is written clarity. When a distributed team spans four time zones, a crisp two-page architecture proposal prevents weeks of misaligned implementation and endless status meetings. In modern software careers, moving from mid-level to senior rarely hinges on memorising one more framework syntax; it depends on spotting systemic risks early, mentoring peers with empathy, and making complexity legible for everyone who will maintain the system tomorrow.",
                "ru": "Не менее важна ясность письменной речи. Когда распределённая команда охватывает четыре часовых пояса, чёткое двухстраничное архитектурное предложение предотвращает недели несогласованной разработки и бесконечных статус-митингов. В современной IT-карьере переход с уровня middle на senior редко зависит от заучивания синтаксиса ещё одного фреймворка; он зависит от умения рано замечать системные риски, с эмпатией наставлять коллег и делать сложность понятной каждому, кто будет поддерживать систему завтра.",
            },
        ],
        "key_words": [
            {"term": "code reviews", "ru": "проверка кода коллегами (код-ревью)"},
            {"term": "subtle bottlenecks", "ru": "неочевидные узкие места (ограничители производительности)"},
            {"term": "deliberate trade-off", "ru": "осознанный компромисс"},
            {"term": "technical debt", "ru": "технический долг"},
            {"term": "onboarding", "ru": "онбординг, ввод нового сотрудника в проект"},
            {"term": "long-term scalability", "ru": "долгосрочная масштабируемость"},
        ],
        "questions": [
            {
                "question": "В чём, по мнению автора, заключается главное отличие работы senior-инженера от представлений новичков?",
                "options": [
                    "Senior-инженеры пишут вдвое больше строчек нового кода в день.",
                    "Значительная часть их работы — чтение, ревью, управление компромиссами, системными рисками и ясными документами.",
                    "Они больше вообще не открывают продакшен-логи.",
                    "Их главная задача — учить синтаксис новых фреймворков каждую неделю.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Вся статья показывает, что ценность senior-инженера — в чтении, code review, балансировке техдолга, письменной ясности и наставничестве.",
            },
            {
                "question": "Как неконтролируемый технический долг отражается на новых сотрудниках (2-й абзац)?",
                "options": [
                    "Им приходится самим вести переговоры с клиентами.",
                    "Он позволяет быстрее закрывать квартальные deliverables.",
                    "Он настолько замедляет онбординг, что даже сильный новичок может три месяца выкатывать небольшую фичу.",
                    "Новичков сразу переводят в инфраструктурную команду.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Во втором абзаце прямо сказано: «that debt slows down onboarding so severely that a talented new hire may need three months just to ship a modest feature safely.»",
            },
            {
                "question": "Что означает слово «legible» в финальном предложении «making complexity legible for everyone»?",
                "options": [
                    "Юридически защищённой от конкурентов.",
                    "Максимально короткой по объёму кода.",
                    "Полностью автоматизированной с помощью тестов.",
                    "Читаемой, ясной и понятной для других людей.",
                ],
                "correct_idx": 3,
                "explanation_ru": "В данном метафорическом контексте «legible» (буквально «разборчивый, читаемый») означает «понятный, прозрачный для тех, кто будет поддерживать систему».",
            },
        ],
    },
    "en_lex_debate_c1": {
        "title": "Should Open-Source AI Models Carry the Same Liability as Commercial Ones?",
        "genre": "📰 Эссе",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Дискуссионная статья об ответственности в сфере открытого ИИ — обращай внимание на лексику дебатов (compelling case, stifle innovation, double-edged sword, accountability, counterproductive).",
        "paragraphs": [
            {
                "en": "As powerful artificial intelligence models become downloadable with a single terminal command, regulators in Brussels and Washington face an urgent dilemma: should non-profit researchers who release open-weight models carry the same legal liability as commercial tech giants? Proponents of strict oversight make a compelling case. Once a model's weights are published online, safety filters can be stripped away in minutes, turning a helpful research tool into a double-edged sword that malicious actors might exploit for fraud or automated disinformation.",
                "ru": "По мере того как мощные модели искусственного интеллекта становятся доступны для скачивания одной командой в терминале, регуляторы в Брюсселе и Вашингтоне сталкиваются с острой дилеммой: должны ли некоммерческие исследователи, публикующие модели с открытыми весами, нести ту же юридическую ответственность, что и коммерческие техгиганты? Сторонники жёсткого надзора приводят веский аргумент. Как только веса модели выложены в сеть, фильтры безопасности можно снять за считанные минуты, превращая полезный научный инструмент в палку о двух концах, которую злоумышленники могут использовать для мошенничества или автоматизированной дезинформации.",
            },
            {
                "en": "Yet university labs and independent developers warn that blanket liability rules would be profoundly counterproductive. Holding a small academic group financially responsible for every downstream misuse of its code would almost certainly stifle innovation and concentrate control of AI inside three or four trillion-dollar corporations. Furthermore, open-source advocates argue that transparency actually strengthens security: when thousands of independent auditors can inspect a model's behaviour, hidden biases and vulnerabilities are exposed far faster than behind closed corporate doors.",
                "ru": "Однако университетские лаборатории и независимые разработчики предупреждают, что огульные правила ответственности оказались бы глубоко контрпродуктивными. Возложение на небольшую научную группу финансовой ответственности за любое последующее злоупотребление её кодом почти наверняка задушило бы инновации и сосредоточило бы контроль над ИИ в руках трёх-четырёх корпораций с триллионной капитализацией. Более того, сторонники open-source утверждают, что прозрачность на самом деле укрепляет безопасность: когда тысячи независимых аудиторов могут проверить поведение модели, скрытые искажения и уязвимости выявляются гораздо быстрее, чем за закрытыми корпоративными дверями.",
            },
            {
                "en": "A growing consensus suggests that binary rules—either total immunity or sweeping punishment—fall short of what this technology demands. Rather than policing the publication of mathematics and weights alone, policymakers are increasingly exploring application-level accountability. Under such a framework, universities remain free to advance open science, while companies deploying models in high-stakes domains like healthcare, lending, or hiring must verify safety and answer for harm. Striking that distinction may be the only sustainable way to safeguard both public trust and scientific openness.",
                "ru": "Растущий консенсус указывает на то, что бинарные правила — либо полный иммунитет, либо повальные санкции — не отвечают требованиям этой технологии. Вместо того чтобы контролировать исключительно публикацию математики и весов, законодатели всё активнее изучают ответственность на уровне конкретного применения. При таком подходе университеты сохраняют свободу развивать открытую науку, тогда как компании, внедряющие модели в чувствительных сферах вроде медицины, кредитования или найма, обязаны проверять безопасность и отвечать за ущерб. Проведение этой грани, возможно, единственный устойчивый способ защитить одновременно общественное доверие и открытость науки.",
            },
        ],
        "key_words": [
            {"term": "compelling case", "ru": "веский, убедительный аргумент"},
            {"term": "double-edged sword", "ru": "палка о двух концах"},
            {"term": "profoundly counterproductive", "ru": "глубоко контрпродуктивный"},
            {"term": "stifle innovation", "ru": "задушить инновации"},
            {"term": "fall short of", "ru": "не дотягивать, не отвечать требованиям"},
            {"term": "application-level accountability", "ru": "ответственность на уровне применения"},
        ],
        "questions": [
            {
                "question": "Какое компромиссное решение описано в третьем абзаце статьи?",
                "options": [
                    "Освободить абсолютно все компании от любой ответственности за ошибки ИИ.",
                    "Разрешить открытые научные публикации, но возложить ответственность на тех, кто внедряет модели в чувствительных областях.",
                    "Полностью запретить публикацию весов моделей в интернете.",
                    "Передать все open-source модели под управление трёх крупнейших корпораций.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В третьем абзаце описана «application-level accountability»: открытая наука остаётся свободной, а компании, применяющие модели в медицине, кредитовании или найме, отвечают за безопасность.",
            },
            {
                "question": "Какой аргумент в защиту безопасности открытых моделей приводят сторонники open-source во втором абзаце?",
                "options": [
                    "Тысячи независимых аудиторов выявляют уязвимости и предвзятость быстрее, чем закрытые корпорации.",
                    "Злоумышленники не умеют скачивать модели через терминал.",
                    "У открытых моделей вообще не бывает скрытых искажений.",
                    "Университетские модели всегда слабее коммерческих.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Во втором абзаце сказано: «when thousands of independent auditors can inspect a model's behaviour, hidden biases and vulnerabilities are exposed far faster than behind closed corporate doors.»",
            },
            {
                "question": "Что означает слово «blanket» в словосочетании «blanket liability rules» во втором абзаце?",
                "options": [
                    "Правила, касающиеся только европейских компаний.",
                    "Секретные правила, скрытые от общественности.",
                    "Мягкие и временные правила.",
                    "Сплошные, огульные, распространяющиеся на всех без исключения.",
                ],
                "correct_idx": 3,
                "explanation_ru": "В дебатной и юридической лексике «blanket rules / blanket ban» означает «сплошные, недифференцированные правила, применяемые ко всем без разбора».",
            },
        ],
    },
    # =========================================================================
    # Uni — JKU Linz AI Track (first 2 of 5 units)
    # =========================================================================
    "jku_ai_ml": {
        "title": "Why Generalization Matters More Than Benchmark Scores",
        "genre": "🔬 Научпоп",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Профильный текст для студентов AI в JKU — обращай внимание на ключевые термины машинного обучения: overfitting, regularization, validation loss, inductive bias и distribution shift.",
        "paragraphs": [
            {
                "en": "When students train their first deep neural network in a JKU lab assignment, few sights feel more rewarding than watching training loss plunge smoothly toward zero. Yet seasoned machine learning researchers treat near-perfect training accuracy with healthy suspicion. A model with millions of parameters can easily memorise quirks and background noise in the training set rather than capturing the underlying signal—a classic failure mode known as overfitting. The moment validation loss begins to climb while training loss keeps falling, the network is no longer learning general principles.",
                "ru": "Когда студенты обучают свою первую глубокую нейросеть в лабораторной работе в JKU, мало что приносит больше радости, чем наблюдение за тем, как функция потерь на обучении плавно падает к нулю. Однако опытные исследователи машинного обучения относятся к почти идеальной точности на обучающей выборке со здоровым подозрением. Модель с миллионами параметров может легко запомнить случайные особенности и фоновый шум обучающего набора вместо того, чтобы уловить истинный сигнал — классический сбой, известный как переобучение. В тот момент, когда ошибка на валидации начинает расти, пока ошибка на обучении продолжает падать, сеть перестаёт усваивать общие закономерности.",
            },
            {
                "en": "To encourage generalization, engineers rely on a toolkit of constraints. Techniques such as weight decay, dropout, and early stopping act as forms of regularization, penalising overly complex decision boundaries during gradient descent. Equally decisive is a model's inductive bias—the structural assumptions baked into its architecture. Convolutional layers assume spatial locality in images, whereas transformers rely on attention across tokens; matching that architectural bias to the problem often yields greater gains than simply scaling up parameter counts.",
                "ru": "Чтобы стимулировать обобщающую способность, инженеры опираются на набор ограничений. Такие техники, как L2-регуляризация (weight decay), dropout и ранняя остановка, выступают формами регуляризации, штрафуя чрезмерно сложные разделяющие границы в процессе градиентного спуска. Не менее решающим фактором является индуктивное смещение модели — структурные предположения, заложенные в её архитектуру. Свёрточные слои предполагают пространственную локальность на изображениях, тогда как трансформеры опираются на механизм внимания между токенами; соответствие такого архитектурного смещения задаче часто даёт больший прирост, чем простое наращивание числа параметров.",
            },
            {
                "en": "Even a model that dominates a static leaderboard can stumble badly once deployed in the wild. Real-world cameras encounter rain, medical scanners vary across hospitals, and user language evolves each month. Under such distribution shift, test accuracy measured on a clean academic benchmark tells only half the story. Robust AI engineering therefore means stress-testing models on out-of-distribution edge cases, calibrating uncertainty estimates, and valuing reliable generalization far above a flashy extra half-percent on a familiar dataset.",
                "ru": "Даже модель, лидирующая в статичном рейтинге бенчмарков, способна серьёзно оступиться при реальном внедрении. Камеры в реальном мире сталкиваются с дождём, медицинские сканеры различаются между больницами, а язык пользователей меняется каждый месяц. В условиях такого сдвига распределения точность на чистом академическом тесте рассказывает лишь половину истории. Поэтому надёжная AI-инженерия означает стресс-тестирование моделей на нетипичных пограничных случаях вне распределения, калибровку оценок неопределённости и приоритет устойчивого обобщения над эффектным лишним полпроцентом на знакомом датасете.",
            },
        ],
        "key_words": [
            {"term": "overfitting", "ru": "переобучение модели"},
            {"term": "validation loss", "ru": "ошибка (потери) на валидационной выборке"},
            {"term": "regularization", "ru": "регуляризация (ограничение сложности модели)"},
            {"term": "gradient descent", "ru": "градиентный спуск"},
            {"term": "inductive bias", "ru": "индуктивное смещение (архитектурные предпосылки)"},
            {"term": "distribution shift", "ru": "сдвиг распределения данных"},
        ],
        "questions": [
            {
                "question": "Какой главный признак переобучения (overfitting) описан в первом абзаце?",
                "options": [
                    "Ошибка на обучении и на валидации одновременно падают до нуля.",
                    "Ошибка на валидации начинает расти, в то время как ошибка на обучении продолжает падать.",
                    "Градиентный спуск останавливается на первой эпохе.",
                    "У модели слишком мало параметров для запоминания данных.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В первом абзаце прямо сказано: «The moment validation loss begins to climb while training loss keeps falling, the network is no longer learning general principles.»",
            },
            {
                "question": "Почему, согласно третьему абзацу, высокий результат на академическом бенчмарке не гарантирует успеха в реальной эксплуатации?",
                "options": [
                    "Потому что в реальном мире возникает сдвиг распределения данных (погода, разные сканеры, меняющийся язык).",
                    "Потому что свёрточные слои не работают на изображениях с камер.",
                    "Потому что регуляризация запрещена в коммерческих системах.",
                    "Потому что академические датасеты всегда слишком велики для трансформеров.",
                ],
                "correct_idx": 0,
                "explanation_ru": "В третьем абзаце приведены примеры distribution shift (дождь, разные больничные сканеры, эволюция языка), из-за которых модель с лидерборда может ошибаться в реальности.",
            },
            {
                "question": "Что означает термин «inductive bias» в контексте второго абзаца?",
                "options": [
                    "Ошибка, возникающая из-за слишком высокого learning rate.",
                    "Процесс случайного отключения нейронов во время обучения.",
                    "Предвзятость оценщиков, проверяющих лабораторную работу.",
                    "Структурные предположения о данных, изначально заложенные в архитектуру модели.",
                ],
                "correct_idx": 3,
                "explanation_ru": "В тексте дано прямое определение: «a model's inductive bias—the structural assumptions baked into its architecture» (например, пространственная локальность у свёрток).",
            },
        ],
    },
    "jku_math": {
        "title": "Seeing Matrices as Geometry: Linear Algebra Behind Neural Networks",
        "genre": "🎓 Статья",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Математическая интуиция для AI-студентов — следи за точным употреблением терминов vector space, linear transformation, eigenvalues, orthogonality, partial derivatives и convexity.",
        "paragraphs": [
            {
                "en": "Many first-semester students initially encounter matrices as intimidating grids of numbers meant for tedious hand multiplication. Yet the moment you shift from arithmetic to geometry, linear algebra comes alive. Every matrix represents a linear transformation that stretches, rotates, reflects, or projects a vector space onto a new set of coordinates. Inside a neural network, each dense layer applies precisely such a transformation before a non-linear activation bends the space so that previously tangled classes become linearly separable.",
                "ru": "Многие студенты первого семестра поначалу воспринимают матрицы как пугающие таблицы чисел для утомительного ручного перемножения. Однако в тот момент, когда вы переходите от арифметики к геометрии, линейная алгебра оживает. Каждая матрица представляет собой линейное преобразование, которое растягивает, поворачивает, отражает или проецирует векторное пространство в новую систему координат. Внутри нейронной сети каждый полносвязный слой применяет именно такое преобразование, прежде чем нелинейная функция активации изгибает пространство, делая ранее переплетённые классы линейно разделимыми.",
            },
            {
                "en": "Two geometric concepts appear repeatedly throughout AI coursework: eigenvalues and orthogonality. Eigenvectors reveal the special axes along which a transformation merely scales vectors without rotating them, while their corresponding eigenvalues measure the stretch factor—an insight central to Principal Component Analysis and stability analysis of deep recurrent layers. Orthogonality, meanwhile, ensures that basis directions carry independent information without redundant overlap, making numerical computations dramatically better conditioned.",
                "ru": "Два геометрических понятия постоянно встречаются на протяжении всего курса ИИ: собственные значения и ортогональность. Собственные векторы показывают особые оси, вдоль которых преобразование лишь масштабирует векторы без поворота, а соответствующие им собственные значения измеряют коэффициент растяжения — идея, лежащая в основе метода главных компонент (PCA) и анализа устойчивости глубоких рекуррентных слоёв. Ортогональность же гарантирует, что базисные направления несут независимую информацию без избыточного перекрытия, делая численные вычисления несравненно лучше обусловленными.",
            },
            {
                "en": "Linear algebra then joins forces with multivariable calculus during optimisation. Because a loss surface depends on millions of weights simultaneously, backpropagation computes partial derivatives with respect to every parameter using the chain rule, assembling them into a gradient vector that points steepest uphill. Stepping in the opposite direction is simple on bowl-shaped landscapes exhibiting convexity, where any local minimum is guaranteed to be global. Deep networks, by contrast, inhabit rugged non-convex terrains—making geometric intuition indispensable for understanding why modern optimisers still manage to converge.",
                "ru": "Затем на этапе оптимизации линейная алгебра объединяется с многомерным математическим анализом. Поскольку поверхность функции потерь зависит от миллионов весов одновременно, алгоритм обратного распространения вычисляет частные производные по каждому параметру по правилу дифференцирования сложной функции, собирая их в вектор градиента, указывающий направление наискорейшего подъёма. Шагать в противоположном направлении просто на чашеобразных ландшафтах, обладающих выпуклостью, где любой локальный минимум гарантированно является глобальным. Глубокие сети, напротив, существуют на пересечённых невыпуклых ландшафтах — и именно поэтому геометрическая интуиция незаменима для понимания того, почему современные оптимизаторы всё равно сходятся.",
            },
        ],
        "key_words": [
            {"term": "linear transformation", "ru": "линейное преобразование"},
            {"term": "vector space", "ru": "векторное пространство"},
            {"term": "eigenvalues", "ru": "собственные значения"},
            {"term": "orthogonality", "ru": "ортогональность"},
            {"term": "partial derivatives", "ru": "частные производные"},
            {"term": "convexity", "ru": "выпуклость (функции / ландшафта)"},
        ],
        "questions": [
            {
                "question": "Какую роль играет нелинейная функция активации после матричного умножения в слое нейросети (1-й абзац)?",
                "options": [
                    "Она перемножает таблицы чисел быстрее, чем линейные слои.",
                    "Она удаляет собственные векторы из матрицы весов.",
                    "Она изгибает пространство, чтобы ранее переплетённые классы стали линейно разделимыми.",
                    "Она превращает невыпуклую поверхность потерь в идеально выпуклую.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В первом абзаце указано: «a non-linear activation bends the space so that previously tangled classes become linearly separable.»",
            },
            {
                "question": "Чем ландшафт оптимизации с выпуклостью (convexity) отличается от ландшафта глубоких нейросетей?",
                "options": [
                    "На выпуклом ландшафте вектор градиента всегда равен нулю.",
                    "На выпуклом ландшафте любой локальный минимум гарантированно является глобальным, а у глубоких сетей ландшафт сложный и невыпуклый.",
                    "Глубокие сети не используют правило дифференцирования сложной функции.",
                    "На выпуклом ландшафте вообще нельзя вычислять частные производные.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В третьем абзаце противопоставлены чашеобразные выпуклые поверхности («where any local minimum is guaranteed to be global») и сложные невыпуклые ландшафты глубоких сетей.",
            },
            {
                "question": "Что геометрически делают собственные векторы (eigenvectors) при линейном преобразовании?",
                "options": [
                    "Указывают направление наискорейшего роста функции потерь.",
                    "Обнуляют все координаты входного вектора.",
                    "Поворачивают все векторы пространства ровно на 90 градусов.",
                    "Задают направления, вдоль которых векторы лишь масштабируются без поворота.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце дано точное геометрическое описание: «Eigenvectors reveal the special axes along which a transformation merely scales vectors without rotating them».",
            },
        ],
    },
    # =========================================================================
    # Uni — JKU Linz AI Track (remaining 3 of 5 units)
    # =========================================================================
    "jku_stats": {
        "title": "When a Significant p-Value Still Tells the Wrong Story",
        "genre": "🔬 Научпоп",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Статистическое мышление для исследователей данных — обрати внимание на термины null hypothesis, confidence interval, confounding variable, statistical power, Bayesian inference и prior distribution.",
        "paragraphs": [
            {
                "en": "Suppose an online learning platform tests twenty new button colours simultaneously and celebrates when one shade of teal beats the control group with a p-value of 0.03. Under standard textbook rules, the team rejects the null hypothesis and rolls out the change to every user. Yet anyone trained in statistics immediately spots the trap: if you run twenty independent significance tests at the five-percent threshold, you expect one false positive purely by chance even when no real effect exists at all.",
                "ru": "Предположим, образовательная онлайн-платформа одновременно тестирует двадцать новых цветов кнопки и празднует победу, когда бирюзовый оттенок обходит контрольную группу с p-значением 0,03. По стандартным учебным правилам команда отвергает нулевую гипотезу и выкатывает изменение на всех пользователей. Однако любой, кто изучал статистику, мгновенно заметит ловушку: если провести двадцать независимых тестов значимости на пятипроцентном пороге, один ложноположительный результат ожидается чисто случайно, даже если никакого реального эффекта вообще нет.",
            },
            {
                "en": "A p-value alone tells you neither how large an effect is nor whether a hidden confounding variable quietly drove the correlation. Imagine a study finding that students who buy expensive headphones earn higher grades; household income, rather than audio quality, is almost certainly the underlying confounder. Responsible analysts therefore report an effect size alongside a ninety-five-percent confidence interval and check statistical power before collecting data—ensuring their sample is neither too tiny to detect genuine gains nor so enormous that microscopic, practically meaningless differences look 'statistically significant.'",
                "ru": "Одно лишь p-значение не говорит ни о величине эффекта, ни о том, не вызвала ли корреляцию скрытая вмешивающаяся переменная. Представьте исследование, обнаружившее, что студенты, покупающие дорогие наушники, получают более высокие оценки: почти наверняка истинным скрытым фактором здесь выступает доход семьи, а не качество звука. Поэтому ответственные аналитики указывают величину эффекта вместе с девяностопятипроцентным доверительным интервалом и заранее рассчитывают статистическую мощность — гарантируя, что выборка не слишком мала для выявления реального эффекта и не настолько гигантская, чтобы микроскопические, практически бессмысленные различия выглядели «статистически значимыми».",
            },
            {
                "en": "Increasingly, researchers in machine learning and medicine also complement frequentist tests with Bayesian inference. Rather than asking how improbable the data would be if no effect existed, Bayesian methods combine a transparent prior distribution with observed likelihood to update the probability of a hypothesis directly. That framework forces analysts to state their initial assumptions openly and shows clearly how strongly new evidence should shift our beliefs—turning statistics from a mechanical ritual of chasing stars into genuine reasoning under uncertainty.",
                "ru": "Всё чаще исследователи в машинном обучении и медицине дополняют частотные тесты байесовским выводом. Вместо того чтобы спрашивать, насколько маловероятными были бы данные при отсутствии эффекта, байесовские методы объединяют прозрачное априорное распределение с наблюдаемым правдоподобием, напрямую обновляя вероятность гипотезы. Такой подход заставляет аналитиков открыто формулировать исходные предпосылки и наглядно показывает, насколько сильно новые данные должны изменить наши убеждения — превращая статистику из механической погони за звёздочками значимости в подлинное рассуждение в условиях неопределённости.",
            },
        ],
        "key_words": [
            {"term": "null hypothesis", "ru": "нулевая гипотеза"},
            {"term": "false positive", "ru": "ложноположительный результат"},
            {"term": "confounding variable", "ru": "вмешивающаяся (спутывающая) переменная"},
            {"term": "confidence interval", "ru": "доверительный интервал"},
            {"term": "statistical power", "ru": "статистическая мощность"},
            {"term": "Bayesian inference", "ru": "байесовский вывод"},
        ],
        "questions": [
            {
                "question": "В чём заключается статистическая ловушка в примере с тестированием двадцати цветов кнопки (1-й абзац)?",
                "options": [
                    "Значение p = 0,03 всегда больше порога 0,05.",
                    "Бирюзовый цвет всегда отталкивает пользователей в контрольной группе.",
                    "При множественном тестировании на пороге 5% примерно один из двадцати тестов даст ложноположительный результат чисто случайно.",
                    "Для A/B-тестов нельзя использовать контрольную группу.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В первом абзаце объясняется проблема множественных сравнений: «if you run twenty independent significance tests at the five-percent threshold, you expect one false positive purely by chance».",
            },
            {
                "question": "Какую роль играет «доход семьи» в примере с дорогими наушниками и оценками (2-й абзац)?",
                "options": [
                    "Это размер доверительного интервала.",
                    "Это скрытая вмешивающаяся переменная (confounding variable), объясняющая ложную связь.",
                    "Это априорное распределение в байесовском тесте.",
                    "Это нулевая гипотеза исследования.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Во втором абзаце доход семьи приведён как классический пример confounding variable — скрытого фактора, который одновременно влияет на обе наблюдаемые величины.",
            },
            {
                "question": "В чём главное концептуальное преимущество байесовского вывода (Bayesian inference), отмеченное в третьем абзаце?",
                "options": [
                    "Он напрямую обновляет вероятность гипотезы, объединяя явно заданное априорное распределение с наблюдаемыми данными.",
                    "Он всегда даёт более низкое p-значение, чем частотный тест.",
                    "Он позволяет полностью обойтись без сбора реальных данных.",
                    "Он гарантирует отсутствие любых исходных предположений.",
                ],
                "correct_idx": 0,
                "explanation_ru": "В третьем абзаце сказано: «Bayesian methods combine a transparent prior distribution with observed likelihood to update the probability of a hypothesis directly.»",
            },
        ],
    },
    "jku_algo_ds": {
        "title": "Choosing the Right Data Structure Before Touching the Optimizer",
        "genre": "🎓 Статья",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Алгоритмы и структуры данных в реальной инженерии — обращай внимание на термины time complexity, hash table, amortized cost, graph traversal, dynamic programming и asymptotic bound.",
        "paragraphs": [
            {
                "en": "When a prototype runs painfully slowly, beginners often jump straight to micro-optimisations—rewriting loops in C++ or renting a pricier cloud server. Yet nine times out of ten, the real culprit is an inappropriate data structure. Searching an unsorted list of one million student records takes linear time complexity, O(n), for every single lookup. Simply indexing those same records inside a hash table drops the expected lookup to constant time, O(1), delivering a thousand-fold speedup before you even touch a compiler flag.",
                "ru": "Когда прототип работает мучительно медленно, новички нередко сразу бросаются в микрооптимизации — переписывают циклы на C++ или арендуют более дорогой облачный сервер. Однако в девяти случаях из десяти истинный виновник — неподходящая структура данных. Поиск по несортированному списку из миллиона записей студентов требует линейной временной сложности O(n) на каждый отдельный запрос. Простое индексирование тех же записей в хеш-таблице снижает ожидаемое время поиска до константного O(1), давая тысячекратное ускорение ещё до того, как вы коснётесь флагов компилятора.",
            },
            {
                "en": "Understanding how structures behave under growth also prevents nasty surprises in production. A dynamic array may occasionally pause to double its capacity and copy elements, yet because resizing happens exponentially less often, its amortized cost per insertion remains constant. Similarly, selecting the right graph traversal strategy changes both speed and correctness: breadth-first search guarantees the shortest hop count in an unweighted social network, whereas priority-queue algorithms such as Dijkstra's handle weighted road maps efficiently.",
                "ru": "Понимание того, как структуры ведут себя при росте объёма данных, также предотвращает неприятные сюрпризы в продакшене. Динамический массив может изредка делать паузу, чтобы удвоить свою ёмкость и скопировать элементы, однако поскольку расширение происходит экспоненциально реже, его амортизированная стоимость одной вставки остаётся константной. Схожим образом выбор правильной стратегии обхода графа меняет и скорость, и корректность: поиск в ширину гарантирует минимальное число шагов в невзвешенной социальной сети, тогда как алгоритмы с очередью с приоритетом вроде алгоритма Дейкстры эффективно работают со взвешенными картами дорог.",
            },
            {
                "en": "For problems with overlapping subproblems—from route planning to DNA sequence alignment—dynamic programming transforms exponential brute-force recursion into sleek polynomial solutions by caching intermediate answers. Still, seasoned algorithm designers never worship an asymptotic bound blindly. On tiny inputs, cache locality and low constant factors can make a humble sorted array outperform an elaborate balanced tree. True mastery lies in knowing both the clean mathematics of Big-O notation and the messy realities of modern hardware.",
                "ru": "В задачах с перекрывающимися подзадачами — от построения маршрутов до выравнивания последовательностей ДНК — динамическое программирование превращает экспоненциальный перебор с рекурсией в изящные полиномиальные решения за счёт кэширования промежуточных ответов. И всё же опытные разработчики алгоритмов никогда не поклоняются асимптотической оценке вслепую. На небольших входных данных локальность кэша и низкие константные множители могут позволить скромному отсортированному массиву обогнать сложное сбалансированное дерево. Подлинное мастерство заключается в знании как чистой математики O-нотации, так и приземлённых реалий современного железа.",
            },
        ],
        "key_words": [
            {"term": "time complexity", "ru": "временная сложность алгоритма"},
            {"term": "hash table", "ru": "хеш-таблица"},
            {"term": "amortized cost", "ru": "амортизированная стоимость (в среднем на операцию)"},
            {"term": "graph traversal", "ru": "обход графа"},
            {"term": "dynamic programming", "ru": "динамическое программирование"},
            {"term": "asymptotic bound", "ru": "асимптотическая оценка (граница сложности)"},
        ],
        "questions": [
            {
                "question": "Что, по мнению автора, обычно является настоящей причиной медленной работы прототипа?",
                "options": [
                    "Использование динамических массивов вместо связанных списков.",
                    "Неудачный выбор структуры данных или алгоритма.",
                    "Отсутствие флагов оптимизации компилятора C++.",
                    "Недостаточно мощный облачный сервер.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В первом абзаце подчёркивается: «nine times out of ten, the real culprit is an inappropriate data structure».",
            },
            {
                "question": "Почему вставка в динамический массив сохраняет константную амортизированную стоимость, несмотря на редкие копирования?",
                "options": [
                    "Потому что динамические массивы используют хеш-таблицу внутри.",
                    "Потому что амортизированная стоимость игнорирует любые операции копирования.",
                    "Потому что копирование элементов выполняется параллельно на другом сервере.",
                    "Потому что при удвоении ёмкости операции расширения случаются экспоненциально реже по мере роста массива.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце указано: «because resizing happens exponentially less often, its amortized cost per insertion remains constant.»",
            },
            {
                "question": "Почему в третьем абзаце автор предупреждает не поклоняться асимптотической оценке (asymptotic bound) вслепую?",
                "options": [
                    "Потому что современное железо не поддерживает сбалансированные деревья.",
                    "Потому что динамическое программирование всегда медленнее рекурсии.",
                    "Потому что на небольших объёмах данных локальность кэша и малые константы могут сделать простой отсортированный массив быстрее сложного дерева.",
                    "Потому что Big-O математически неверна для графов.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В третьем абзаце сказано: «On tiny inputs, cache locality and low constant factors can make a humble sorted array outperform an elaborate balanced tree.»",
            },
        ],
    },
    "jku_academic": {
        "title": "How to Write a Reproducible Seminar Paper at JKU",
        "genre": "🎓 Статья",
        "cefr": "C1",
        "reading_time_min": 3,
        "intro_ru": "Практическое руководство по написанию академических статей и семинарских работ — обращай внимание на термины literature review, methodology, empirical evidence, ablation study, peer review и reproducibility.",
        "paragraphs": [
            {
                "en": "Writing your first research seminar paper can feel very different from solving weekly problem sets. In an exam, there is a single correct answer waiting at the bottom of the page; in academic writing, your job is to construct a transparent argument backed by empirical evidence. A strong paper begins with a focused literature review that does more than list twenty summaries in chronological order. Instead, it synthesises prior work, identifies a clear open gap, and motivates why your specific research question deserves attention.",
                "ru": "Написание первой исследовательской семинарской работы сильно отличается от решения еженедельных задачников. На экзамене внизу страницы ждёт один правильный ответ; в академическом письме ваша задача — выстроить прозрачную аргументацию, подкреплённую эмпирическими доказательствами. Сильная статья начинается со сфокусированного обзора литературы, который не сводится к хронологическому перечислению двадцати аннотаций. Вместо этого он синтезирует предшествующие работы, выявляет чёткий нерешённый пробел и обосновывает, почему именно ваш исследовательский вопрос заслуживает внимания.",
            },
            {
                "en": "Once the question is framed, the methodology section acts as an engineering blueprint. Reviewers should be able to understand your dataset splits, hyperparameters, and evaluation metrics without guessing hidden steps. Equally valuable in AI research is a disciplined ablation study: by systematically removing or swapping one component of your proposed model at a time, you demonstrate which design choice actually drives the improvement rather than claiming credit for accidental noise or lucky random seeds.",
                "ru": "Как только вопрос сформулирован, раздел методологии служит инженерным чертежом. Рецензенты должны понимать, как вы разделили датасет, какие выбрали гиперпараметры и метрики оценки, не угадывая скрытых шагов. Столь же ценным в исследованиях по ИИ является дисциплинированное исследование абляции (ablation study): последовательно убирая или заменяя по одному компоненту предложенной модели, вы доказываете, какое именно проектное решение даёт прирост, вместо того чтобы приписывать успех случайному шуму или удачному random seed.",
            },
            {
                "en": "Finally, modern computer science treats reproducibility as a pillar of scientific integrity, not an optional afterthought. Publishing clean code, pinned library versions, and exact seeds allows another student in Linz—or anywhere in the world—to verify your tables within an afternoon. Before submitting your draft for peer review, step back and ask a ruthless question: have you reported limitations as candidly as successes? Paradoxically, acknowledging where a method fails makes your conclusions far more credible to experienced examiners.",
                "ru": "Наконец, современная информатика рассматривает воспроизводимость как опору научной добросовестности, а не как необязательное дополнение. Публикация чистого кода, зафиксированных версий библиотек и точных random seeds позволяет другому студенту в Линце — или в любой точке мира — проверить ваши таблицы за один день. Перед отправкой черновика на рецензирование остановитесь и задайте себе беспощадный вопрос: столь же честно ли вы описали ограничения, как и успехи? Как ни парадоксально, признание того, где метод не срабатывает, делает ваши выводы гораздо более убедительными для опытных экзаменаторов.",
            },
        ],
        "key_words": [
            {"term": "empirical evidence", "ru": "эмпирические доказательства (данные опытов)"},
            {"term": "literature review", "ru": "обзор научной литературы"},
            {"term": "methodology", "ru": "методология исследования"},
            {"term": "ablation study", "ru": "исследование абляции (покомпонентная проверка вклада)"},
            {"term": "reproducibility", "ru": "воспроизводимость результатов"},
            {"term": "peer review", "ru": "экспертное рецензирование"},
        ],
        "questions": [
            {
                "question": "Чем, согласно первому абзацу, качественный обзор литературы (literature review) отличается от слабого?",
                "options": [
                    "Он должен содержать ровно двадцать статей в хронологическом порядке.",
                    "Он синтезирует предыдущие работы, выявляет открытый пробел и обосновывает ценность вашего вопроса.",
                    "Он пишется в самом конце статьи после выводов.",
                    "Он пересказывает только работы преподавателей вашего университета.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В первом абзаце сказано: «does more than list twenty summaries in chronological order. Instead, it synthesises prior work, identifies a clear open gap, and motivates why your specific research question deserves attention.»",
            },
            {
                "question": "Какую цель преследует исследование абляции (ablation study) в AI-статье?",
                "options": [
                    "Пошагово отключая или заменяя компоненты модели, показать, что именно вызывает улучшение метрик.",
                    "Уменьшить объём раздела методологии вдвое.",
                    "Подобрать наиболее удачный random seed для публикации.",
                    "Удалить самые слабые результаты из финальных таблиц.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Во втором абзаце дано ясное определение: «by systematically removing or swapping one component... you demonstrate which design choice actually drives the improvement».",
            },
            {
                "question": "Какой парадокс академического письма подчёркивается в конце третьего абзаца?",
                "options": [
                    "Публикация кода снижает оригинальность исследования.",
                    "Экзаменаторы оценивают только таблицы, не читая обсуждение.",
                    "Честное описание ограничений и случаев сбоя метода повышает доверие к вашим выводам.",
                    "Чем длиннее статья, тем меньше ей доверяют рецензенты.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В финале сказано: «Paradoxically, acknowledging where a method fails makes your conclusions far more credible to experienced examiners.»",
            },
        ],
    },
    # =========================================================================
    # C2 (4 units)
    # =========================================================================
    "en_c2_ellipsis_fronting": {
        "title": "Brilliant the Theory May Be; Messy Remains the Practice",
        "genre": "📰 Эссе",
        "cefr": "C2",
        "reading_time_min": 3,
        "intro_ru": "Стилистически отточенное эссе уровня C2 — отмечай эллипсис, субституцию (so, nor, do so) и вынос членов предложения вперёд (fronting: Brilliant though..., Such was..., Strange as it may sound).",
        "paragraphs": [
            {
                "en": "Compelling though an economic model may appear on a seminar whiteboard, real human behaviour rarely obeys tidy equations. Policy analysts regularly draft reforms assuming citizens will respond with textbook rationality; seldom do they pause to ask whether people actually will. Strange as it may sound, a brilliantly engineered incentive scheme can unravel overnight simply because its wording alienates the very community it was meant to help. Theory promises clean symmetry; practice delivers friction, habit, and pride.",
                "ru": "Сколь бы убедительной ни казалась экономическая модель на семинарской доске, реальное поведение людей редко подчиняется аккуратным уравнениям. Политические аналитики регулярно составляют реформы, полагая, что граждане откликнутся с хрестоматийной рациональностью; редко они останавливаются, чтобы спросить, действительно ли те так поступят. Как бы странно это ни звучало, блестяще спроектированная система стимулов может развалиться в одночасье лишь потому, что её формулировки отталкивают именно то сообщество, которому она должна была помочь. Теория обещает чистую симметрию; практика приносит трение, привычку и гордость.",
            },
            {
                "en": "Such was the enthusiasm surrounding smart-city dashboards a decade ago that several municipalities poured millions into gleaming control rooms while neglecting basic pavement repairs. Critics warned that sensors alone could not mend public trust, and events soon proved them right—not because data was useless, far from it, but because citizens wanted potholes filled before algorithms optimised streetlamp dimming. Those who listened early adjusted course; those who refused to do so watched ambitious pilots quietly shelved after the next election.",
                "ru": "Таков был энтузиазм вокруг панелей управления «умными городами» десятилетие назад, что несколько муниципалитетов вложили миллионы в сверкающие диспетчерские, пренебрегая элементарным ремонтом тротуаров. Критики предупреждали, что одни датчики не способны восстановить общественное доверие, и события вскоре подтвердили их правоту — вовсе не потому, что данные были бесполезны, отнюдь нет, а потому, что горожане хотели заделанных ям прежде, чем алгоритмы оптимизируют приглушение фонарей. Те, кто прислушался рано, скорректировали курс; отказавшиеся же сделать это наблюдали, как амбициозные пилоты тихо клали на полку после следующих выборов.",
            },
            {
                "en": "None of this implies that rigorous theory should be discarded—nor should empirical modelling be dismissed as ivory-tower abstraction. Elegant the blueprint may be, yet only through patient dialogue with practitioners does it earn durability. Good planners design with humility: they test assumptions small, revise them swiftly when reality pushes back, and remember that a modest reform embraced by residents achieves infinitely more than a flawless framework imposed from above.",
                "ru": "Ничто из этого не означает, что строгую теорию следует отбросить — равно как не стоит списывать эмпирическое моделирование со счетов как оторванную от жизни абстракцию. Изящным может быть чертёж, но лишь в терпеливом диалоге с практиками он обретает прочность. Хорошие проектировщики работают со скромностью: они проверяют гипотезы на малом масштабе, быстро пересматривают их при сопротивлении реальности и помнят, что скромная реформа, принятая жителями, достигает несравненно большего, чем безупречная схема, навязанная сверху.",
            },
        ],
        "key_words": [
            {"term": "compelling though", "ru": "сколь бы убедительным ни был (уступительный вынос)"},
            {"term": "strange as it may sound", "ru": "как бы странно это ни звучало"},
            {"term": "such was the enthusiasm", "ru": "таков был энтузиазм (инверсия с such)"},
            {"term": "far from it", "ru": "отнюдь нет, совсем наоборот"},
            {"term": "refused to do so", "ru": "отказались сделать это (субституция)"},
            {"term": "ivory-tower abstraction", "ru": "оторванная от жизни кабинетная абстракция"},
        ],
        "questions": [
            {
                "question": "Какую центральную идею отстаивает автор этого эссе?",
                "options": [
                    "Теория ценна, но она становится жизнеспособной только в сочетании с практическим диалогом, скромностью и вниманием к реальным нуждам людей.",
                    "Граждане всегда реагируют на реформы строго рационально.",
                    "Экономические модели и данные полностью бесполезны для городского управления.",
                    "Муниципалитетам вообще не следует внедрять цифровые датчики.",
                ],
                "correct_idx": 0,
                "explanation_ru": "В третьем абзаце автор прямо резюмирует: теорию не нужно отбрасывать, но прочность она обретает лишь через диалог с практиками и готовность корректировать гипотезы.",
            },
            {
                "question": "Почему, согласно второму абзацу, ряд пилотных проектов «умных городов» потерпел неудачу?",
                "options": [
                    "Из-за технических ошибок в алгоритмах уличного освещения.",
                    "Потому что власти вложились в эффектные диспетчерские, проигнорировав базовые запросы горожан вроде ремонта дорог и тротуаров.",
                    "Потому что на проекты не хватило финансирования.",
                    "Потому что критики запретили собирать городские данные.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Во втором абзаце указано, что муниципалитеты тратили миллионы на диспетчерские, пренебрегая ремонтом тротуаров и ям, и те, кто не скорректировал курс, лишились проектов после выборов.",
            },
            {
                "question": "Что замещает субституция «to do so» в фразе «those who refused to do so» (2-й абзац)?",
                "options": [
                    "Отказались строить диспетчерские.",
                    "Отказались отключать уличные фонари.",
                    "Отказались скорректировать курс, прислушавшись к обратной связи («adjusted course»).",
                    "Отказались участвовать в выборах.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В предыдущей части предложения сказано «Those who listened early adjusted course», поэтому «refused to do so» лаконично заменяет «refused to adjust course».",
            },
        ],
    },
    "en_c2_inversion_participles": {
        "title": "Had Earlier Planners Looked Beyond the Motorway",
        "genre": "📰 Эссе",
        "cefr": "C2",
        "reading_time_min": 3,
        "intro_ru": "Высокорегистровое эссе об эволюции европейских городов — следи за бессоюзной условной инверсией (Had..., Were..., Should...) и независимыми причастными оборотами (Weather permitting, That said, Having weathered...).",
        "paragraphs": [
            {
                "en": "Had mid-century municipal planners looked fifty years beyond the boom of private motoring, dozens of historic riverfronts across Europe might never have been buried beneath six-lane expressways. Seduced by glossy visions of effortless speed, city councils tore up tram tracks and carved concrete arteries straight through medieval quarters. Having weathered centuries of floods and shifting trade routes, entire neighbourhoods found themselves severed from their own waterfronts within a single decade.",
                "ru": "Загляни муниципальные планировщики середины прошлого века на пятьдесят лет дальше бума личных автомобилей, десятки исторических набережных Европы, возможно, никогда не были бы погребены под шестиполосными магистралями. Обольщённые глянцевыми образами стремительной езды, городские советы выкорчёвывали трамвайные пути и прорезали бетонные артерии прямо сквозь средневековые кварталы. Пережив столетия наводнений и перемен торговых путей, целые районы за одно десятилетие оказались отрезаны от собственной воды.",
            },
            {
                "en": "Were today's mayors to treat those concrete scars as permanent facts of nature, urban decline would be all but assured. Fortunately, a bold wave of reclamation is quietly redrawing the map. From Seoul's restored Cheonggyecheon stream to pedestrianised stretches along the Danube, sunken highways are being dismantled, their embankments replanted with native reeds and shaded promenades. Funding permitting, several mid-sized Austrian towns now intend to reconnect residential districts to river parks by burying through-traffic in compact tunnels.",
                "ru": "Отнесись сегодняшние мэры к этим бетонным шрамам как к неизменным законам природы, упадок городов был бы практически предрешён. К счастью, смелая волна возвращения пространства тихо перекраивает карту. От восстановленного ручья Чхонгечхон в Сеуле до пешеходных участков вдоль Дуная утопленные магистрали демонтируются, а их берега вновь засаживают местным тростником и тенистыми променадами. Если позволит финансирование, несколько австрийских городов среднего размера намерены вновь соединить жилые кварталы с прибрежными парками, убрав транзитный трафик в компактные тоннели.",
            },
            {
                "en": "Should such projects continue to deliver measurable drops in noise and respiratory illness, the twentieth-century orthodoxy of car-first engineering may soon look as archaic as factory chimneys beside schoolyards. All things considered, tearing down a motorway requires far more political nerve than pouring one, for drivers notice a lost lane long before they appreciate a quieter square. Yet once the dust settles and cafés spill back toward the water, few residents ever ask for the asphalt to return.",
                "ru": "Если подобные проекты продолжат приносить измеримое снижение шума и респираторных заболеваний, ортодоксия XX века — проектирование «сначала для машин» — вскоре может показаться такой же архаичной, как фабричные трубы рядом со школьными дворами. Взвесив всё, снос автострады требует куда большего политического мужества, чем её строительство, ведь водители замечают потерянную полосу задолго до того, как оценят тихую площадь. Однако как только оседает пыль и кафе вновь выходят к воде, мало кто из жителей когда-либо просит вернуть асфальт обратно.",
            },
        ],
        "key_words": [
            {"term": "had mid-century municipal planners looked", "ru": "загляни планировщики середины века... (инверсия 3-го типа)"},
            {"term": "having weathered", "ru": "пережив, выстояв перед (перфектное причастие)"},
            {"term": "were today's mayors to treat", "ru": "отнесись сегодняшние мэры... (инверсия 2-го типа)"},
            {"term": "funding permitting", "ru": "если позволит финансирование (абсолютный оборот)"},
            {"term": "should such projects continue", "ru": "если подобные проекты продолжат... (инверсия 1-го типа)"},
            {"term": "all things considered", "ru": "принимая во внимание все обстоятельства"},
        ],
        "questions": [
            {
                "question": "Почему снос городской магистрали требует, по словам автора, большего политического мужества, чем её строительство?",
                "options": [
                    "Потому что снос всегда стоит в десять раз дороже, чем тоннель.",
                    "Потому что речные парки невозможно засадить местными растениями.",
                    "Потому что водители мгновенно ощущают потерю полосы задолго до того, как проявляются плюсы тихой набережной.",
                    "Потому что жители требуют вернуть фабричные трубы к воде.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В третьем абзаце автор объясняет: «for drivers notice a lost lane long before they appreciate a quieter square».",
            },
            {
                "question": "Какие реальные примеры возвращения набережных людям упоминаются во втором абзаце?",
                "options": [
                    "Закрытие всех трамвайных линий в Европе.",
                    "Строительство новых шестиполосных мостов над реками.",
                    "Только средневековые кварталы в Испании и Италии.",
                    "Восстановленный ручей Чхонгечхон в Сеуле, пешеходные участки вдоль Дуная и планы австрийских городов.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце прямо названы «Seoul's restored Cheonggyecheon stream», «pedestrianised stretches along the Danube» и планы нескольких австрийских городов.",
            },
            {
                "question": "Какую грамматическую конструкцию представляет оборот «Funding permitting» во втором абзаце?",
                "options": [
                    "Независимый причастный оборот (nominative absolute) со значением условия «если позволит финансирование».",
                    "Ошибочно сокращённый инфинитив.",
                    "Герундий в роли подлежащего.",
                    "Страдательный залог в прошедшем времени.",
                ],
                "correct_idx": 0,
                "explanation_ru": "«Funding permitting» (как и «Weather permitting», «Time permitting») — устойчивый абсолютный причастный оборот уровня C2 со значением условия.",
            },
        ],
    },
    "en_c2_nuance_modality": {
        "title": "The Quiet Power of Saying Less Than You Mean",
        "genre": "📰 Эссе",
        "cefr": "C2",
        "reading_time_min": 3,
        "intro_ru": "Эссе о тонкостях прагматики и сдержанной речи на уровне C2 — замечай тонкие модальные оттенки (might well have, need hardly, could scarcely, would have us believe, be bound to).",
        "paragraphs": [
            {
                "en": "In an era when every product announcement would have us believe it is 'revolutionary,' understatement has quietly become the sharpest instrument of persuasion. You need hardly raise your voice in a boardroom or an academic defence to command authority; indeed, an overly theatrical claim is bound to trigger scepticism among seasoned listeners. When a physicist remarks that a surprising measurement 'merits closer scrutiny,' colleagues understand at once that the original theory might well have collapsed.",
                "ru": "В эпоху, когда каждый анонс продукта пытается заставить нас поверить, будто он «революционный», сдержанное преуменьшение незаметно стало самым острым инструментом убеждения. Едва ли нужно повышать голос в переговорной или на защите диссертации, чтобы завоевать авторитет; напротив, чрезмерно театральное заявление неминуемо вызовет скепсис у искушённой аудитории. Когда физик замечает, что неожиданное измерение «заслуживает более пристального изучения», коллеги мгновенно понимают, что исходная теория вполне могла рухнуть.",
            },
            {
                "en": "Non-native speakers who have mastered grammar textbooks can still be caught out by this pragmatic restraint, especially in British and academic English. A reviewer writing that a draft 'could perhaps benefit from tighter structure' is not offering an optional cosmetic tweak; she could scarcely be signalling more politely that the argument currently wanders off course. Likewise, a mentor saying 'you might want to double-check section three' may as well be flashing a bright amber warning light over a logical flaw.",
                "ru": "Неносителей языка, блестяще освоивших учебники грамматики, эта прагматическая сдержанность всё равно может застать врасплох — особенно в британском и академическом английском. Рецензент, пишущий, что черновик «возможно, выиграл бы от более стройной структуры», не предлагает необязательный косметический штрих; едва ли можно ещё вежливее дать понять, что аргументация сейчас сбивается с курса. Точно так же наставник, говорящий «вам, возможно, стоит перепроверить третий раздел», с тем же успехом мог бы включить яркий жёлтый сигнал тревоги над логической ошибкой.",
            },
            {
                "en": "Yet diplomatic understatement should never be confused with evasion. There are moments—when safety is compromised or integrity is at stake—when ambiguity will not do and plain speech must prevail. Still, in everyday intellectual exchange, leaving a margin of measured restraint shows respect for your listener's intelligence. One could hardly ask for a better mark of C2 fluency than knowing precisely when to whisper a reservation and when to state an objection outright.",
                "ru": "Однако дипломатическую сдержанность никогда не следует путать с уклончивостью. Бывают моменты — когда под угрозой безопасность или принципиальная честность — когда двусмысленность недопустима и должна восторжествовать прямая речь. И всё же в повседневном интеллектуальном обмене небольшая доля взвешенной сдержанности демонстрирует уважение к интеллекту собеседника. Трудно представить более точный признак владения языком на уровне C2, чем умение безошибочно чувствовать, когда мягко намекнуть на оговорку, а когда заявить возражение напрямик.",
            },
        ],
        "key_words": [
            {"term": "would have us believe", "ru": "пытается заставить нас поверить"},
            {"term": "need hardly", "ru": "едва ли нужно"},
            {"term": "is bound to", "ru": "неминуемо, гарантированно (вызовет)"},
            {"term": "might well have", "ru": "вполне могла (произойти)"},
            {"term": "could scarcely", "ru": "едва ли могла бы"},
            {"term": "may as well", "ru": "с таким же успехом может"},
        ],
        "questions": [
            {
                "question": "Что, согласно второму абзацу, на самом деле обычно означает вежливый комментарий рецензента «could perhaps benefit from tighter structure»?",
                "options": [
                    "Что рецензент не дочитал третий раздел статьи.",
                    "Что автору нужно добавить больше эмоциональных прилагательных.",
                    "Что структура текста безупречна и править ничего не нужно.",
                    "Вежливый, но серьёзный сигнал о том, что аргументация сейчас сбивается с курса и требует переработки.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце прямо расшифрован этот прагматический код: «she could scarcely be signalling more politely that the argument currently wanders off course.»",
            },
            {
                "question": "В каких ситуациях, по мнению автора (3-й абзац), дипломатическая сдержанность неуместна?",
                "options": [
                    "На научных защитах и в переговорных.",
                    "Когда под угрозой находится безопасность или принципиальная честность.",
                    "При написании рецензий в британских журналах.",
                    "В любых разговорах с носителями языка.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В третьем абзаце указано: «when safety is compromised or integrity is at stake—when ambiguity will not do and plain speech must prevail.»",
            },
            {
                "question": "Какой оттенок смысла вносит конструкция «would have us believe» в первом предложении?",
                "options": [
                    "Выражает мягкий скепсис и иронию: реклама пытается убедить нас в том, что вряд ли соответствует истине.",
                    "Указывает на повторяющееся действие в далёком прошлом.",
                    "Выражает вежливую просьбу к читателю.",
                    "Автор полностью соглашается с тем, что новые продукты революционны.",
                ],
                "correct_idx": 0,
                "explanation_ru": "Устойчивая C2-конструкция «would have someone believe» всегда несёт оттенок сомнения или иронии по поводу преувеличенного утверждения.",
            },
        ],
    },
    "en_c2_idioms_rhetoric": {
        "title": "When Rhetoric Outruns Reality: Decoding Corporate Metaphors",
        "genre": "📰 Эссе",
        "cefr": "C2",
        "reading_time_min": 3,
        "intro_ru": "Риторический анализ языка корпораций и медиа — отмечай высокорегистровые идиомы и связки C2 (pay lip service to, watershed moment, ring hollow, by the same token, in no small measure, beg the question).",
        "paragraphs": [
            {
                "en": "Leaf through almost any corporate sustainability report today, and a familiar chorus of grand metaphors leaps off the page. Every modest software update is hailed as a watershed moment; every routine reorganisation is reframed as 'unlocking human potential.' Yet when lofty pledges are not matched by transparent budgets, such declarations swiftly ring hollow. Too many institutions merely pay lip service to long-term ethics while rewarding executives exclusively for next quarter's share price.",
                "ru": "Пролистайте почти любой современный корпоративный отчёт об устойчивом развитии — и со страниц тут же зазвучит знакомый хор громких метафор. Каждое скромное обновление софта провозглашают переломной вехой; каждую рутинную реорганизацию переупаковывают как «раскрытие человеческого потенциала». Но когда возвышенные обещания не подкреплены прозрачными бюджетами, подобные декларации быстро звучат фальшиво. Слишком многие институты лишь на словах поддерживают долгосрочную этику, одновременно премируя топ-менеджеров исключительно за курс акций в следующем квартале.",
            },
            {
                "en": "Public cynicism toward institutional language stems in no small measure from this widening gulf between polished vocabulary and everyday reality. Claiming that a company is 'putting people first' on the very morning it eliminates customer-support teams does not merely irritate observers—it begs the question of what the phrase was ever supposed to mean. By the same token, university brochures promising 'transformative interdisciplinary synergy' often obscure far simpler, far more valuable truths: small seminar groups, attentive professors, and time to think.",
                "ru": "Общественный цинизм в отношении официального языка в немалой степени проистекает из этой растущей пропасти между отполированной лексикой и повседневной реальностью. Заявление о том, что компания «ставит людей на первое место», в то самое утро, когда она сокращает отделы поддержки, не просто раздражает наблюдателей — оно порождает закономерный вопрос, что эта фраза вообще должна была означать. Точно так же университетские брошюры, обещающие «трансформативную междисциплинарную синергию», часто затуманивают куда более простые и ценные вещи: небольшие семинарские группы, внимательных преподавателей и время на размышление.",
            },
            {
                "en": "None of this is an argument against eloquence. Vivid rhetoric, when anchored in concrete evidence, can rally citizens behind genuinely difficult reforms and clarify complex choices. The test of honest prose is remarkably simple: strip away the slogans and see whether a verifiable commitment remains standing. Where clarity and candour guide the pen, words build trust; where jargon hides accountability, even the most musical metaphor eventually collapses under its own weight.",
                "ru": "Ничто из сказанного не является аргументом против красноречия. Яркая риторика, когда она опирается на конкретные факты, способна объединить граждан вокруг действительно сложных реформ и прояснить непростой выбор. Проверка честной прозы поразительно проста: снимите лозунги и посмотрите, останется ли стоять проверяемое обязательство. Там, где пером руководят ясность и искренность, слова создают доверие; там, где жаргон прячет ответственность, даже самая музыкальная метафора в конце концов рушится под собственным весом.",
            },
        ],
        "key_words": [
            {"term": "watershed moment", "ru": "переломный момент, историческая веха"},
            {"term": "ring hollow", "ru": "звучать фальшиво, неискренне"},
            {"term": "pay lip service to", "ru": "поддерживать лишь на словах"},
            {"term": "in no small measure", "ru": "в немалой степени"},
            {"term": "by the same token", "ru": "точно так же, по той же самой причине"},
            {"term": "clarity and candour", "ru": "ясность и искренность (откровенность)"},
        ],
        "questions": [
            {
                "question": "Какой простой критерий проверки «честной прозы» предлагает автор в третьем абзаце?",
                "options": [
                    "Полностью отказаться от любых метафор и ярких выражений.",
                    "Убрать лозунги и проверить, остаётся ли за текстом конкретное, проверяемое обязательство.",
                    "Убедиться, что текст содержит термины вроде «междисциплинарная синергия».",
                    "Сократить любой корпоративный отчёт до одного абзаца.",
                ],
                "correct_idx": 1,
                "explanation_ru": "В третьем абзаце прямо сформулирован тест: «strip away the slogans and see whether a verifiable commitment remains standing.»",
            },
            {
                "question": "Чем, согласно второму абзацу, вредят шаблонные фразы в университетских брошюрах?",
                "options": [
                    "Они нарушают правила английской грамматики.",
                    "Они делают брошюры слишком короткими для печати.",
                    "Они отпугивают корпоративных спонсоров.",
                    "Они затуманивают по-настоящему важные и конкретные преимущества (малые группы, внимательных преподавателей, время на размышление).",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце указано, что пышные формулировки «often obscure far simpler, far more valuable truths: small seminar groups, attentive professors, and time to think.»",
            },
            {
                "question": "Что означает идиома «pay lip service to long-term ethics» в первом абзаце?",
                "options": [
                    "Проводить открытые дебаты об этике каждый квартал.",
                    "Отказываться публиковать корпоративные отчёты.",
                    "Поддерживать этические принципы только на словах, не подтверждая их реальными действиями.",
                    "Выделять крупный бюджет на этические программы.",
                ],
                "correct_idx": 2,
                "explanation_ru": "Идиома «pay lip service to something» означает «декларировать поддержку на словах, без реального исполнения на деле».",
            },
        ],
    },
    # =========================================================================
    # DE — Deutsch A1 Starter (1 unit, ~125–140 words across 3 paragraphs)
    # =========================================================================
    "de_a1_start": {
        "title": "Mein erster Monat an der JKU in Linz",
        "genre": "💬 История",
        "cefr": "A1",
        "reading_time_min": 2,
        "intro_ru": "Короткий рассказ о первом месяце учёбы в Линце на немецком A1 — обрати внимание на правило V2 (глагол всегда на 2-м месте), артикли der/die/das и модальные глаголы.",
        "paragraphs": [
            {
                "en": "Hallo! Ich heiße Lukas und ich komme aus Prag. Seit Oktober studiere ich Künstliche Intelligenz an der JKU in Linz. Mein Campus ist groß, modern und sehr grün. Jeden Morgen fahre ich mit der Straßenbahn zur Universität. Die Fahrt dauert nur fünfzehn Minuten, und im Wagen lese ich oft neue Wörter.",
                "ru": "Привет! Меня зовут Лукас, и я из Праги. С октября я изучаю искусственный интеллект в JKU в Линце. Мой кампус большой, современный и очень зелёный. Каждое утро я езжу в университет на трамвае. Поездка длится всего пятнадцать минут, и в вагоне я часто читаю новые слова.",
            },
            {
                "en": "Heute habe ich zwei Vorlesungen: am Vormittag Mathematik und nach dem Mittagessen Programmieren. In der Mensa esse ich meistens Suppe oder Pasta mit meinen neuen Freunden. Der Professor erklärt ein einfaches Beispiel an der Tafel, aber manchmal spricht er sehr schnell. Dann frage ich freundlich: „Könnten Sie bitte etwas langsamer sprechen?“",
                "ru": "Сегодня у меня две лекции: до обеда математика, а после обеда программирование. В студенческой столовой я обычно ем суп или пасту со своими новыми друзьями. Профессор объясняет простой пример у доски, но иногда говорит очень быстро. Тогда я вежливо спрашиваю: «Не могли бы вы говорить немного медленнее, пожалуйста?»",
            },
            {
                "en": "Am Nachmittag lerne ich in der Bibliothek. Dort ist es ruhig, und ich kann mich gut konzentrieren. Am Abend möchte ich noch eine Stunde Deutsch üben, denn das Leben in Österreich macht mir viel Spaß.",
                "ru": "Во второй половине дня я занимаюсь в библиотеке. Там тихо, и я могу хорошо сосредоточиться. Вечером я хочу ещё час попрактиковать немецкий, ведь жизнь в Австрии приносит мне много радости.",
            },
        ],
        "key_words": [
            {"term": "mit der Straßenbahn", "ru": "на трамвае"},
            {"term": "zwei Vorlesungen", "ru": "две лекции"},
            {"term": "in der Mensa", "ru": "в студенческой столовой"},
            {"term": "ein einfaches Beispiel", "ru": "простой пример"},
            {"term": "etwas langsamer sprechen", "ru": "говорить немного медленнее"},
            {"term": "am Nachmittag", "ru": "после обеда / во второй половине дня"},
        ],
        "questions": [
            {
                "question": "Как Лукас добирается до университета каждое утро и сколько это занимает?",
                "options": [
                    "На поезде из Праги каждый день.",
                    "На велосипеде за 20 минут.",
                    "На трамвае, дорога занимает всего 15 минут.",
                    "Пешком за полчаса.",
                ],
                "correct_idx": 2,
                "explanation_ru": "В первом абзаце сказано: «Jeden Morgen fahre ich mit der Straßenbahn zur Universität. Die Fahrt dauert nur fünfzehn Minuten».",
            },
            {
                "question": "Какие две лекции у Лукаса сегодня?",
                "options": [
                    "История и английский язык.",
                    "Немецкий язык и физика.",
                    "Две лекции по искусственному интеллекту вечером.",
                    "Математика до обеда и программирование после обеда.",
                ],
                "correct_idx": 3,
                "explanation_ru": "Во втором абзаце указано: «Heute habe ich zwei Vorlesungen: am Vormittag Mathematik und nach dem Mittagessen Programmieren.»",
            },
            {
                "question": "Почему в предложениях «Heute habe ich...» и «Am Nachmittag lerne ich...» глагол стоит перед подлежащим «ich»?",
                "options": [
                    "Потому что в немецком подлежащее всегда ставится в самый конец.",
                    "По правилу V2: если на 1-м месте стоит обстоятельство времени, спрягаемый глагол всё равно обязан остаться на 2-м месте.",
                    "Потому что это вопросительные предложения.",
                    "Потому что глаголы haben и lernen — модальные.",
                ],
                "correct_idx": 1,
                "explanation_ru": "Это главное правило порядка слов в немецком (V2): спрягаемый глагол всегда занимает 2-ю позицию, поэтому при выносе «Heute» или «Am Nachmittag» на 1-е место «ich» уходит сразу после глагола.",
            },
        ],
    },
}
