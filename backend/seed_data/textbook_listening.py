"""
Realistic 2-speaker Listening dialogues, interviews, team calls, and mini-seminars
for all 33 Pavlingo textbook units (32 English A1–C2 & JKU AI + 1 German A1).

Each entry includes:
- title, format, cefr, context_ru
- 2 speakers with accent/gender metadata for multi-voice TTS playback
- 8–10 natural conversational turns with idiomatic Russian translations
- 3 Cambridge/IELTS-style comprehension questions with explanations
"""

from typing import Any, Dict

TEXTBOOK_LISTENING: Dict[str, Dict[str, Any]] = {
    "en_a1_foundations": {
        "title": "Morning Routine Before the Lecture",
        "format": "🎙 Диалог",
        "cefr": "A1",
        "context_ru": "Двое первокурсников встречаются в кампусном кафе перед утренней парой и обсуждают свой распорядок дня.",
        "speakers": [
            {
                "id": "A",
                "name": "Sophie",
                "role": "First-year student (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Liam",
                "role": "Classmate (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Morning, Liam! You're here early today. Do you always get to campus before eight?",
                "ru": "Доброе утро, Лиам! Ты сегодня рано. Ты всегда приезжаешь в кампус до восьми?"
            },
            {
                "speaker": "B",
                "text": "Not always, no. Usually I wake up at seven thirty and take the tram at eight ten, but today I have a quick meeting with my tutor.",
                "ru": "Нет, не всегда. Обычно я просыпаюсь в семь тридцать и сажусь на трамвай в восемь десять, но сегодня у меня короткая встреча с тьютором."
            },
            {
                "speaker": "A",
                "text": "Oh, nice! Is your tutor friendly?",
                "ru": "О, здорово! Твой тьютор дружелюбный?"
            },
            {
                "speaker": "B",
                "text": "Yeah, she's great. She lives near the library and always brings her dog to the park at lunchtime. What about you? Do you take the bus?",
                "ru": "Да, она отличная. Она живёт рядом с библиотекой и в обед всегда приводит свою собаку в парк. А ты? Ты ездишь на автобусе?"
            },
            {
                "speaker": "A",
                "text": "No, I don't need the bus. My flat is only ten minutes away, so I walk every morning. It wakes me up!",
                "ru": "Нет, мне не нужен автобус. Моя квартира всего в десяти минутах отсюда, так что я хожу пешком каждое утро. Это меня бодрит!"
            },
            {
                "speaker": "B",
                "text": "Lucky you! Do you drink coffee before class, or are you a tea person?",
                "ru": "Везёт тебе! Ты пьёшь кофе перед занятиями или предпочитаешь чай?"
            },
            {
                "speaker": "A",
                "text": "I love tea at home, but here I always buy a black coffee. I have two maths lectures on Tuesdays, and they're pretty long.",
                "ru": "Дома я люблю чай, но здесь всегда покупаю чёрный кофе. По вторникам у меня две лекции по математике, и они довольно длинные."
            },
            {
                "speaker": "B",
                "text": "Same here! Look, it's almost eight thirty. Let's grab our cups and walk over to Room twelve.",
                "ru": "У меня то же самое! Смотри, уже почти восемь тридцать. Давай возьмём стаканчики и пойдём в двенадцатую аудиторию."
            }
        ],
        "questions": [
            {
                "question": "Почему Лиам приехал в кампус раньше обычного?",
                "options": [
                    "У него короткая встреча с тьютором",
                    "Он перепутал расписание трамвая",
                    "У него сегодня дополнительная пара по математике",
                    "Он хотел погулять в парке с собакой"
                ],
                "correct_idx": 0,
                "explanation_ru": "Лиам прямо объясняет причину: «today I have a quick meeting with my tutor»."
            },
            {
                "question": "Как Софи обычно добирается до университета?",
                "options": [
                    "На велосипеде вместе с соседкой",
                    "Пешком, потому что живёт близко",
                    "На автобусе",
                    "На трамвае"
                ],
                "correct_idx": 1,
                "explanation_ru": "Софи говорит: «My flat is only ten minutes away, so I walk every morning»."
            },
            {
                "question": "Что Софи пьёт именно в кампусном кафе?",
                "options": [
                    "Только зелёный чай",
                    "Она вообще не пьёт горячие напитки до лекций",
                    "Латте с овсяным молоком",
                    "Чёрный кофе, хотя дома предпочитает чай"
                ],
                "correct_idx": 3,
                "explanation_ru": "Софи уточняет: «I love tea at home, but here I always buy a black coffee»."
            }
        ]
    },
    "en_a2_past_future": {
        "title": "Weekend Trip and Next Week's Plans",
        "format": "🎙 Диалог",
        "cefr": "A2",
        "context_ru": "Ханна и Бен обсуждают поездку на прошедшие выходные и строят планы на следующую неделю.",
        "speakers": [
            {
                "id": "A",
                "name": "Hannah",
                "role": "University student (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Ben",
                "role": "Friend (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Hey Ben! How was your weekend? Did you go to Salzburg like you planned?",
                "ru": "Привет, Бен! Как прошли выходные? Ты съездил в Зальцбург, как планировал?"
            },
            {
                "speaker": "B",
                "text": "I did! I took the early train on Saturday morning and stayed at my cousin's place. The weather was freezing, though.",
                "ru": "Да! Я поехал на раннем поезде в субботу утром и остановился у двоюродного брата. Правда, погода была ледяная."
            },
            {
                "speaker": "A",
                "text": "Oh no, did it rain the whole time?",
                "ru": "О нет, дождь шёл всё время?"
            },
            {
                "speaker": "B",
                "text": "Luckily no—it only rained on Saturday afternoon, so we visited a small museum and ate huge plates of pasta. On Sunday the sun came out, and we walked up to the fortress.",
                "ru": "К счастью, нет — дождь шёл только в субботу днём, так что мы сходили в небольшой музей и съели огромные порции пасты. В воскресенье вышло солнце, и мы поднялись к крепости."
            },
            {
                "speaker": "A",
                "text": "That sounds awesome. I stayed home and finished my coding assignment. It took me four hours!",
                "ru": "Звучит потрясающе. А я осталась дома и доделала задание по программированию. На это ушло четыре часа!"
            },
            {
                "speaker": "B",
                "text": "Oof, at least it's done now. Are you going to relax a bit next weekend?",
                "ru": "Ох, по крайней мере теперь оно готово. Ты собираешься немного отдохнуть на следующих выходных?"
            },
            {
                "speaker": "A",
                "text": "Definitely. My sister is coming to visit on Friday night, and we're going to rent bikes by the river on Saturday.",
                "ru": "Обязательно. В пятницу вечером приезжает моя сестра, а в субботу мы собираемся взять напрокат велосипеды у реки."
            },
            {
                "speaker": "B",
                "text": "Nice! I think I'll join you for coffee afterwards if you're free. I'll text you on Friday.",
                "ru": "Круто! Думаю, я присоединюсь к вам на кофе после этого, если будете свободны. Напишу тебе в пятницу."
            }
        ],
        "questions": [
            {
                "question": "Что Бен и его двоюродный брат сделали в субботу днём из-за дождя?",
                "options": [
                    "Остались дома и смотрели фильмы",
                    "Пошли в музей и поели пасты",
                    "Уехали обратно на вечернем поезде",
                    "Поднялись к крепости под зонтами"
                ],
                "correct_idx": 1,
                "explanation_ru": "Бен рассказывает: «it only rained on Saturday afternoon, so we visited a small museum and ate huge plates of pasta»."
            },
            {
                "question": "Как Ханна провела прошлые выходные?",
                "options": [
                    "Каталась на велосипеде вдоль реки",
                    "Ездила к сестре в другой город",
                    "Работала в кафе все два дня",
                    "Осталась дома и четыре часа делала задание по программированию"
                ],
                "correct_idx": 3,
                "explanation_ru": "Ханна говорит: «I stayed home and finished my coding assignment. It took me four hours!»."
            },
            {
                "question": "О чём они договорились на следующие выходные?",
                "options": [
                    "Ханна поможет Бену с заданием в субботу утром",
                    "Бен напишет в пятницу и, возможно, зайдёт на кофе после их велопрогулки",
                    "Все трое поедут в Зальцбург",
                    "Бен приедет встречать сестру Ханны на вокзале"
                ],
                "correct_idx": 1,
                "explanation_ru": "Бен говорит: «I think I'll join you for coffee afterwards if you're free. I'll text you on Friday»."
            }
        ]
    },
    "en_a2_comparison_quantifiers": {
        "title": "Comparing Two Student Apartments",
        "format": "🎙 Диалог",
        "cefr": "A2",
        "context_ru": "Майя и Том сравнивают две съёмные квартиры, которые они посмотрели для следующего семестра.",
        "speakers": [
            {
                "id": "A",
                "name": "Maya",
                "role": "Exchange student (CA)",
                "accent": "en-CA",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Tom",
                "role": "Flatmate (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "So, Tom, which flat did you like better—the one on River Street or the one near the park?",
                "ru": "Ну что, Том, какая квартира понравилась тебе больше — на Ривер-стрит или рядом с парком?"
            },
            {
                "speaker": "B",
                "text": "Honestly, it's tough. The River Street flat is much bigger and has more natural light, especially in the kitchen.",
                "ru": "Честно говоря, сложно выбрать. Квартира на Ривер-стрит намного больше, и там больше естественного света, особенно на кухне."
            },
            {
                "speaker": "A",
                "text": "True, but it's also a lot noisier because of the main road. And there isn't much storage space in the bedrooms.",
                "ru": "Верно, но там и гораздо шумнее из-за главной дороги. И в спальнях мало места для хранения вещей."
            },
            {
                "speaker": "B",
                "text": "Yeah, I noticed that too. The park flat is smaller, sure, but it's definitely quieter and slightly cheaper every month.",
                "ru": "Да, я тоже это заметил. Квартира у парка меньше, конечно, но она точно тише и чуть дешевле каждый месяц."
            },
            {
                "speaker": "A",
                "text": "How many minutes does it take to get to university from the park one?",
                "ru": "Сколько минут добираться до университета от квартиры у парка?"
            },
            {
                "speaker": "B",
                "text": "About fifteen by bike—five minutes faster than from River Street. Plus, there are a few good supermarkets right around the corner.",
                "ru": "Около пятнадцати на велосипеде — на пять минут быстрее, чем с Ривер-стрит. Плюс прямо за углом есть несколько хороших супермаркетов."
            },
            {
                "speaker": "A",
                "text": "Only one problem: there's very little room in the hallway for two bikes.",
                "ru": "Только одна проблема: в прихожей совсем мало места для двух велосипедов."
            },
            {
                "speaker": "B",
                "text": "Actually, the landlord showed me a locked bike shed in the courtyard! So we don't need to keep them inside at all.",
                "ru": "Вообще-то хозяин показал мне закрытый велосарай во дворе! Так что нам вообще не придётся держать их внутри."
            },
            {
                "speaker": "A",
                "text": "Oh, that changes everything! The park apartment is clearly the best choice for us.",
                "ru": "О, это всё меняет! Квартира у парка — явно лучший вариант для нас."
            }
        ],
        "questions": [
            {
                "question": "В чём главный плюс квартиры на Ривер-стрит, по словам Тома?",
                "options": [
                    "Она больше по площади и светлее",
                    "Она находится на тихой пешеходной улице",
                    "В спальнях есть большие встроенные шкафы",
                    "Она дешевле и ближе к супермаркетам"
                ],
                "correct_idx": 0,
                "explanation_ru": "Том отмечает: «The River Street flat is much bigger and has more natural light»."
            },
            {
                "question": "Какое сомнение было у Майи насчёт квартиры у парка?",
                "options": [
                    "Рядом нет продуктовых магазинов",
                    "До университета ехать слишком долго",
                    "В прихожей слишком мало места для двух велосипедов",
                    "Кухня оказалась слишком тёмной"
                ],
                "correct_idx": 2,
                "explanation_ru": "Майя переживает: «there's very little room in the hallway for two bikes»."
            },
            {
                "question": "Почему Майя в итоге соглашается выбрать квартиру у парка?",
                "options": [
                    "Квартиру на Ривер-стрит уже сдали другим студентам",
                    "Выяснилось, что во дворе есть закрытое помещение для велосипедов",
                    "Хозяин согласился снизить арендную плату",
                    "Том пообещал отдать ей большую спальню"
                ],
                "correct_idx": 1,
                "explanation_ru": "Том упоминает «a locked bike shed in the courtyard», после чего Майя говорит: «that changes everything!»."
            }
        ]
    },
    "en_a2_everyday_situations": {
        "title": "Sorting Out a Train Delay and Café Order",
        "format": "🎙 Диалог",
        "cefr": "A2",
        "context_ru": "Клэр и Сэм ждут задержанный поезд на вокзале и решают, чем заняться и что заказать в буфете.",
        "speakers": [
            {
                "id": "A",
                "name": "Claire",
                "role": "Traveller (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Sam",
                "role": "Colleague (AU)",
                "accent": "en-AU",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Sam, did you hear the announcement? Our 10:15 train to Vienna is delayed by forty minutes.",
                "ru": "Сэм, ты слышал объявление? Наш поезд в Вену на 10:15 задерживается на сорок минут."
            },
            {
                "speaker": "B",
                "text": "Forty minutes? Seriously? Let me check the departure board... Oh right, signal failure near the next station.",
                "ru": "Сорок минут? Серьёзно? Дай проверю табло отправления... А, точно, сбой сигнала возле следующей станции."
            },
            {
                "speaker": "A",
                "text": "Should we ask at the ticket desk if we can take the regional train on Platform 4 instead?",
                "ru": "Может, спросим в кассе, можно ли вместо этого сесть на региональный поезд с четвёртой платформы?"
            },
            {
                "speaker": "B",
                "text": "Wait—that one stops at every small town, so it actually arrives later than our delayed express. Let's just wait here and get something to eat.",
                "ru": "Подожди — тот останавливается в каждом маленьком городке, так что на самом деле он приедет позже нашего задержанного экспресса. Давай просто подождём здесь и перекусим."
            },
            {
                "speaker": "A",
                "text": "Good point. Could you watch my suitcase while I go to the bakery counter?",
                "ru": "Резонно. Можешь присмотреть за моим чемоданом, пока я схожу к стойке пекарни?"
            },
            {
                "speaker": "B",
                "text": "Of course! Could you grab me a cheese pretzel and a flat white with oat milk? Here's a ten-euro note.",
                "ru": "Конечно! Захватишь мне сырный брецель и флэт-уайт на овсяном молоке? Вот купюра в десять евро."
            },
            {
                "speaker": "A",
                "text": "Sure thing. Do you want sugar with that, or just plain?",
                "ru": "Без проблем. Тебе с сахаром или без?"
            },
            {
                "speaker": "B",
                "text": "No sugar, thanks. And don't forget to keep the receipt—our company pays for travel snacks if the train is over thirty minutes late.",
                "ru": "Без сахара, спасибо. И не забудь сохранить чек — наша компания оплачивает перекусы в дороге, если поезд опаздывает больше чем на тридцать минут."
            }
        ],
        "questions": [
            {
                "question": "Почему Сэм отговаривает Клэр пересаживаться на региональный поезд?",
                "options": [
                    "Их билеты не действуют на региональных поездах",
                    "В региональном поезде нет свободных мест",
                    "Он делает много остановок и прибудет ещё позже",
                    "Четвёртая платформа закрыта на ремонт"
                ],
                "correct_idx": 2,
                "explanation_ru": "Сэм объясняет: «that one stops at every small town, so it actually arrives later than our delayed express»."
            },
            {
                "question": "Что Сэм просит Клэр купить для него?",
                "options": [
                    "Сырный брецель и флэт-уайт на овсяном молоке без сахара",
                    "Круассан и чёрный кофе с сахаром",
                    "Только воду и билет на другой поезд",
                    "Сэндвич и апельсиновый сок"
                ],
                "correct_idx": 0,
                "explanation_ru": "Сэм заказывает «a cheese pretzel and a flat white with oat milk» и добавляет «No sugar, thanks»."
            },
            {
                "question": "Зачем нужно сохранить чек из пекарни?",
                "options": [
                    "Чтобы получить скидку на следующий кофе",
                    "Компания возмещает расходы на еду при задержке поезда более 30 минут",
                    "Чтобы вернуть деньги за билет в кассе",
                    "Без чека нельзя выйти на платформу"
                ],
                "correct_idx": 1,
                "explanation_ru": "Сэм напоминает: «our company pays for travel snacks if the train is over thirty minutes late»."
            }
        ]
    },
    "en_b1_perfect_vs_past": {
        "title": "Moving Abroad for a Semester",
        "format": "📻 Интервью",
        "cefr": "B1",
        "context_ru": "Ведущая студенческого подкаста расспрашивает Марко о его опыте учёбы по обмену в Австрии.",
        "speakers": [
            {
                "id": "A",
                "name": "Rachel",
                "role": "Campus podcast host (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Marco",
                "role": "Exchange student (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Welcome to Campus Voices, Marco! You've been in Linz for nearly four months now. Have you settled in?",
                "ru": "Добро пожаловать в «Голоса кампуса», Марко! Ты в Линце уже почти четыре месяца. Успел освоиться?"
            },
            {
                "speaker": "B",
                "text": "Thanks, Rachel! Yeah, it feels like home already, though the first two weeks were a bit chaotic.",
                "ru": "Спасибо, Рэйчел! Да, здесь уже как дома, хотя первые две недели были немного хаотичными."
            },
            {
                "speaker": "A",
                "text": "What happened when you first arrived?",
                "ru": "Что случилось, когда ты только приехал?"
            },
            {
                "speaker": "B",
                "text": "Well, I landed in Vienna on a Sunday evening and realized I'd forgotten to book my dorm key pickup! Luckily, a local student helped me find a hostel for the night.",
                "ru": "Ну, я прилетел в Вену в воскресенье вечером и понял, что забыл забронировать получение ключей от общежития! К счастью, местный студент помог мне найти хостел на ночь."
            },
            {
                "speaker": "A",
                "text": "Oh, what a start! Since then, have you picked up much German?",
                "ru": "Вот это начало! С тех пор ты успел подтянуть немецкий?"
            },
            {
                "speaker": "B",
                "text": "A fair bit! I've taken an intensive A1 course at the university, and I've already ordered food and opened a bank account in German. Last week I even watched a German comedy without subtitles—well, I understood about half of it!",
                "ru": "Довольно неплохо! Я прошёл интенсивный курс A1 в университете и уже заказывал еду и открывал банковский счёт на немецком. На прошлой неделе я даже посмотрел немецкую комедию без субтитров — ну, понял примерно половину!"
            },
            {
                "speaker": "A",
                "text": "That's impressive! Have you travelled anywhere else in Europe yet?",
                "ru": "Впечатляет! Ты уже успел съездить куда-нибудь ещё в Европе?"
            },
            {
                "speaker": "B",
                "text": "I went to Prague in October and Munich in November, so I've ticked off two big cities. I haven't seen the Alps properly yet, though—that's top of my list before my exams start.",
                "ru": "Я съездил в Прагу в октябре и в Мюнхен в ноябре, так что два крупных города уже отметил. Правда, я ещё толком не видел Альпы — это первый пункт в моём списке до начала экзаменов."
            },
            {
                "speaker": "A",
                "text": "Make sure you go soon—the snow looks incredible right now!",
                "ru": "Обязательно съезди поскорее — снег сейчас выглядит невероятно!"
            }
        ],
        "questions": [
            {
                "question": "Какая проблема возникла у Марко в первый вечер после прилёта?",
                "options": [
                    "Его банковская карта не сработала в хостеле",
                    "Последний поезд из Вены в Линц отменили",
                    "Авиакомпания потеряла его багаж",
                    "Он забыл заранее оформить получение ключей от общежития"
                ],
                "correct_idx": 3,
                "explanation_ru": "Марко вспоминает: «I'd forgotten to book my dorm key pickup!», из-за чего пришлось ночевать в хостеле."
            },
            {
                "question": "Как Марко оценивает свой опыт просмотра немецкой комедии без субтитров?",
                "options": [
                    "Он понял примерно половину, но доволен прогрессом",
                    "Он сдался через десять минут",
                    "Он смотрел её с английскими субтитрами",
                    "Он всё понял без малейших трудностей"
                ],
                "correct_idx": 0,
                "explanation_ru": "Марко с улыбкой уточняет: «well, I understood about half of it!»."
            },
            {
                "question": "Куда Марко ещё НЕ успел съездить, но очень хочет до экзаменов?",
                "options": [
                    "В Прагу",
                    "В Вену",
                    "В Альпы",
                    "В Мюнхен"
                ],
                "correct_idx": 2,
                "explanation_ru": "Марко говорит: «I haven't seen the Alps properly yet, though—that's top of my list before my exams start»."
            }
        ]
    },
    "en_b1_continuous_narrative": {
        "title": "The Power Cut During a Live Demo",
        "format": "🎙 Диалог",
        "cefr": "B1",
        "context_ru": "Хлоя рассказывает Итану о неожиданном происшествии во время презентации учебного проекта.",
        "speakers": [
            {
                "id": "A",
                "name": "Chloe",
                "role": "CS student (AU)",
                "accent": "en-AU",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Ethan",
                "role": "Project teammate (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Ethan, you will not believe what happened in Lab 3 while you were away at the dentist!",
                "ru": "Итан, ты не поверишь, что случилось в третьей лаборатории, пока ты был у стоматолога!"
            },
            {
                "speaker": "B",
                "text": "Uh-oh. Please tell me our robotics demo didn't catch fire again.",
                "ru": "Ой-ой. Только скажи, что наша презентация робота снова не загорелась."
            },
            {
                "speaker": "A",
                "text": "No, nothing caught fire! Everything was going smoothly at first. I was showing the professor how the sensor tracks objects, and two other teams were watching from the back.",
                "ru": "Нет, ничего не загорелось! Сначала всё шло гладко. Я показывала профессору, как датчик отслеживает объекты, а две другие команды наблюдали с задних рядов."
            },
            {
                "speaker": "B",
                "text": "Okay, so what went wrong?",
                "ru": "Ладно, и что же пошло не так?"
            },
            {
                "speaker": "A",
                "text": "Right as I was explaining the live dashboard, the lights flickered and the whole building lost power! The projector went dead, and the Wi-Fi cut out instantly.",
                "ru": "Прямо в тот момент, когда я объясняла интерактивную панель, свет замигал и во всём здании пропало электричество! Проектор погас, и Wi-Fi мгновенно отрубился."
            },
            {
                "speaker": "B",
                "text": "No way! Were people panicking?",
                "ru": "Да ладно! Народ запаниковал?"
            },
            {
                "speaker": "A",
                "text": "Not really—a couple of students were laughing in the dark, and someone turned on their phone flashlight. Honestly, I was sweating, because my laptop battery was at twelve percent.",
                "ru": "Не совсем — пара студентов смеялись в темноте, и кто-то включил фонарик на телефоне. Честно говоря, меня бросило в пот, потому что заряд ноутбука был на двенадцати процентах."
            },
            {
                "speaker": "B",
                "text": "So did the professor reschedule us?",
                "ru": "Так профессор перенёс нашу защиту?"
            },
            {
                "speaker": "A",
                "text": "Actually, no! I had saved an offline recording of the test run on my laptop, so we finished the demo right on my screen. He was seriously impressed that we'd prepared a backup!",
                "ru": "На самом деле нет! Я заранее сохранила на ноутбуке офлайн-запись тестового запуска, так что мы закончили демонстрацию прямо на моём экране. Его реально впечатлило, что мы подготовили запасной вариант!"
            }
        ],
        "questions": [
            {
                "question": "Что именно делала Хлоя в момент, когда отключилось электричество?",
                "options": [
                    "Чинила перегревшийся датчик робота",
                    "Объясняла работу интерактивной панели (live dashboard)",
                    "Звонила Итану, чтобы спросить про презентацию",
                    "Заряжала ноутбук у розетки в конце зала"
                ],
                "correct_idx": 1,
                "explanation_ru": "Хлоя рассказывает: «Right as I was explaining the live dashboard, the lights flickered and the whole building lost power!»."
            },
            {
                "question": "Почему Хлоя сильно разволновалась во время отключения света?",
                "options": [
                    "В темноте кто-то случайно уронил робота",
                    "У неё оставалось всего 12% заряда на ноутбуке",
                    "У неё не было с собой флешки с презентацией",
                    "Профессор разозлился и хотел поставить незачёт"
                ],
                "correct_idx": 1,
                "explanation_ru": "Хлоя признаётся: «I was sweating, because my laptop battery was at twelve percent»."
            },
            {
                "question": "Чем в итоге закончилась демонстрация проекта?",
                "options": [
                    "Хлоя показала заранее сохранённую офлайн-запись на ноутбуке, и профессор остался доволен",
                    "Свет включили через две минуты, и всё продолжили на проекторе",
                    "Команде пришлось сдавать проект только в письменном виде",
                    "Защиту перенесли на следующую неделю"
                ],
                "correct_idx": 0,
                "explanation_ru": "Хлоя говорит: «I had saved an offline recording of the test run on my laptop, so we finished the demo right on my screen. He was seriously impressed»."
            }
        ]
    },
    "en_b1_modals": {
        "title": "Preparing for an Oral Exam Without Panicking",
        "format": "🎙 Диалог",
        "cefr": "B1",
        "context_ru": "Дэниел переживает перед устным экзаменом, и Нора делится с ним практическими советами.",
        "speakers": [
            {
                "id": "A",
                "name": "Nora",
                "role": "Senior student (IE)",
                "accent": "en-IE",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Daniel",
                "role": "Second-year student (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Daniel, you look exhausted. Have you been staying up late for Professor Klein's oral exam?",
                "ru": "Дэниел, ты выглядишь вымотанным. Ты сидишь допоздна из-за устного экзамена профессора Кляйна?"
            },
            {
                "speaker": "B",
                "text": "Yeah, I stayed up until two reading all twelve chapters again. I'm terrified I might freeze up and forget everything.",
                "ru": "Да, я сидел до двух ночи, перечитывая все двенадцать глав. Я в ужасе, что могу застыть и всё забыть."
            },
            {
                "speaker": "A",
                "text": "Okay, first of all, you really shouldn't pull all-nighters before an oral—your brain needs sleep to recall words quickly.",
                "ru": "Так, во-первых, тебе точно не стоит не спать ночами перед устным экзаменом — мозгу нужен сон, чтобы быстро вспоминать слова."
            },
            {
                "speaker": "B",
                "text": "I know, I know. Do we have to memorize every single formula on the syllabus?",
                "ru": "Знаю, знаю. А нам обязательно заучивать каждую формулу из программы?"
            },
            {
                "speaker": "A",
                "text": "No, you don't have to memorize all of them! When I took it last year, he cared way more about whether you could explain the intuition behind the main ideas.",
                "ru": "Нет, не обязательно учить их все! Когда я сдавала в прошлом году, его гораздо больше интересовало, можешь ли ты объяснить суть главных идей."
            },
            {
                "speaker": "B",
                "text": "Wait, really? So if I can't remember an exact constant, I won't fail automatically?",
                "ru": "Погоди, правда? То есть если я не вспомню точную константу, меня не завалят автоматически?"
            },
            {
                "speaker": "A",
                "text": "Definitely not. You can just say, 'I'm not sure of the exact number, but here's how the equation behaves.' What you mustn't do is bluff—he spots guessing immediately!",
                "ru": "Точно нет. Можешь просто сказать: «Я не уверен в точном числе, но вот как ведёт себя уравнение». Чего тебе точно нельзя делать, так это блефовать — он мгновенно распознаёт угадывание!"
            },
            {
                "speaker": "B",
                "text": "That's a huge relief. Could we do a ten-minute mock Q&A tomorrow afternoon?",
                "ru": "Какое огромное облегчение. Могли бы мы провести десятиминутную тренировку вопросов и ответов завтра днём?"
            },
            {
                "speaker": "A",
                "text": "Sure! Bring your summary notes, and you'll be fine—you must know this material way better than you think.",
                "ru": "Конечно! Приноси свои краткие конспекты, и всё будет отлично — ты наверняка знаешь материал намного лучше, чем тебе кажется."
            }
        ],
        "questions": [
            {
                "question": "Что, по опыту Норы, профессор Кляйн ценит на устном экзамене больше всего?",
                "options": [
                    "Красивые слайды с графиками",
                    "Идеальное знание всех формул и констант наизусть",
                    "Умение объяснить логику и суть ключевых концепций",
                    "Быстрые ответы без пауз на размышление"
                ],
                "correct_idx": 2,
                "explanation_ru": "Нора объясняет: «he cared way more about whether you could explain the intuition behind the main ideas»."
            },
            {
                "question": "От какой ошибки Нора строго предостерегает Дэниела?",
                "options": [
                    "От просьбы повторить вопрос",
                    "От того, чтобы говорить слишком медленно",
                    "От попыток блефовать и угадывать ответ",
                    "От использования кратких конспектов при подготовке"
                ],
                "correct_idx": 2,
                "explanation_ru": "Нора прямо предупреждает: «What you mustn't do is bluff—he spots guessing immediately!»."
            },
            {
                "question": "Как изменилось настроение Дэниела к концу разговора?",
                "options": [
                    "Он решил перенести экзамен на следующий семестр",
                    "Он почувствовал облегчение и предложил провести тренировочный опрос",
                    "Он обиделся на совет Норы высыпаться",
                    "Он всё ещё уверен, что провалится без знания констант"
                ],
                "correct_idx": 1,
                "explanation_ru": "Дэниел говорит: «That's a huge relief. Could we do a ten-minute mock Q&A tomorrow afternoon?»."
            }
        ]
    },
    "en_b1_articles_preps": {
        "title": "Designing a Distraction-Free Study Desk",
        "format": "📻 Интервью",
        "cefr": "B1",
        "context_ru": "Журналистка студенческого блога общается с дизайнером интерьеров о том, как обустроить удобное рабочее место дома.",
        "speakers": [
            {
                "id": "A",
                "name": "Emily",
                "role": "Student blogger (US)",
                "accent": "en-US",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Oliver",
                "role": "Workspace designer (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Oliver, a lot of students study in tiny dorm rooms. What's the biggest mistake people make when setting up a desk?",
                "ru": "Оливер, многие студенты учатся в крошечных комнатах в общежитии. Какую самую большую ошибку люди допускают при организации стола?"
            },
            {
                "speaker": "B",
                "text": "Hands down, clutter! They keep everything on the desk—old receipts, three mugs, tangled chargers—and then wonder why they can't focus on their work.",
                "ru": "Однозначно беспорядок! Они держат на столе всё подряд — старые чеки, три кружки, запутанные зарядки — а потом удивляются, почему не могут сосредоточиться на работе."
            },
            {
                "speaker": "A",
                "text": "Guilty as charged! Where should a desk actually go in a small room?",
                "ru": "Признаюсь, сама грешу этим! А где вообще лучше поставить стол в маленькой комнате?"
            },
            {
                "speaker": "B",
                "text": "If possible, place it beside a window rather than directly in front of one. Direct glare on the screen tires your eyes out by the afternoon.",
                "ru": "Если возможно, поставьте его сбоку от окна, а не прямо перед ним. Прямые блики на экране утомляют глаза уже к середине дня."
            },
            {
                "speaker": "A",
                "text": "Good tip! What about lighting at night? Is an overhead ceiling light enough?",
                "ru": "Хороший совет! А как насчёт освещения вечером? Одного потолочного света достаточно?"
            },
            {
                "speaker": "B",
                "text": "Usually not. A warm desk lamp positioned on the opposite side of your writing hand prevents harsh shadows across your notebook.",
                "ru": "Обычно нет. Настольная лампа с тёплым светом, поставленная с противоположной стороны от пишущей руки, избавляет от резких теней на тетради."
            },
            {
                "speaker": "A",
                "text": "And what's the one affordable item that makes the biggest difference?",
                "ru": "А какая одна недорогая вещь даёт наибольший эффект?"
            },
            {
                "speaker": "B",
                "text": "A simple laptop stand and an external keyboard. Raising the screen to eye level saves your neck during long study sessions, and you can tuck the keyboard away at the end of the day.",
                "ru": "Простая подставка для ноутбука и внешняя клавиатура. Подъём экрана на уровень глаз бережёт шею во время долгих занятий, а клавиатуру можно убрать в конце дня."
            }
        ],
        "questions": [
            {
                "question": "Почему Оливер не рекомендует ставить рабочий стол прямо перед окном?",
                "options": [
                    "Некуда поставить настольную лампу",
                    "Прохожие на улице отвлекают от учёбы",
                    "От окна часто дует холодный воздух",
                    "Прямые блики на экране быстро утомляют глаза"
                ],
                "correct_idx": 3,
                "explanation_ru": "Оливер поясняет: «place it beside a window rather than directly in front of one. Direct glare on the screen tires your eyes out by the afternoon»."
            },
            {
                "question": "С какой стороны советует ставить настольную лампу дизайнер?",
                "options": [
                    "С противоположной стороны от пишущей руки",
                    "Со стороны пишущей руки",
                    "Строго за монитором ноутбука",
                    "На полу рядом со столом"
                ],
                "correct_idx": 0,
                "explanation_ru": "Он уточняет: «positioned on the opposite side of your writing hand prevents harsh shadows across your notebook»."
            },
            {
                "question": "Какую недорогую покупку Оливер называет самой полезной для студентов?",
                "options": [
                    "Ортопедическое кресло с подголовником",
                    "Большой настенный органайзер для чеков",
                    "Шумоподавляющие наушники",
                    "Подставку для ноутбука и внешнюю клавиатуру"
                ],
                "correct_idx": 3,
                "explanation_ru": "Оливер рекомендует «A simple laptop stand and an external keyboard», чтобы поднять экран на уровень глаз и разгрузить шею."
            }
        ]
    },
    "en_b1_idioms_bridge": {
        "title": "Getting Through a Tough Hackathon Weekend",
        "format": "🎙 Диалог",
        "cefr": "B1",
        "context_ru": "Зои и Лукас обсуждают свой опыт участия в 48-часовом хакатоне и то, как им удалось довести проект до конца.",
        "speakers": [
            {
                "id": "A",
                "name": "Zoe",
                "role": "Design student (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Lucas",
                "role": "Software student (CA)",
                "accent": "en-CA",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Lucas! I heard your team won third place at the weekend hackathon. Congrats!",
                "ru": "Лукас! Я слышала, ваша команда заняла третье место на хакатоне в выходные. Поздравляю!"
            },
            {
                "speaker": "B",
                "text": "Thanks, Zoe! Honestly, it was touch and go until Sunday morning—we nearly threw in the towel twice.",
                "ru": "Спасибо, Зои! Честно говоря, всё висело на волоске до самого утра воскресенья — мы чуть не сдались дважды."
            },
            {
                "speaker": "A",
                "text": "No way! What made it so stressful?",
                "ru": "Да ладно! Почему было так напряжённо?"
            },
            {
                "speaker": "B",
                "text": "Well, on Friday night we bit off more than we could chew. We tried to build an entire mobile app with voice recognition, live maps, and a social feed in forty-eight hours.",
                "ru": "Ну, в пятницу вечером мы замахнулись на большее, чем могли потянуть. Мы попытались собрать целое мобильное приложение с распознаванием голоса, интерактивными картами и соцлентой за сорок восемь часов."
            },
            {
                "speaker": "A",
                "text": "Whoa, that's way too much for one weekend! How did you turn things around?",
                "ru": "Ого, это слишком много для одних выходных! Как вам удалось переломить ситуацию?"
            },
            {
                "speaker": "B",
                "text": "A mentor stopped by on Saturday afternoon and told us to go back to the drawing board on the scope. We cut the social feed completely and focused on making the voice feature rock-solid.",
                "ru": "В субботу днём заглянул ментор и сказал нам пересмотреть масштаб задачи с нуля. Мы полностью вырезали соцленту и сосредоточились на том, чтобы довести голосовую функцию до идеала."
            },
            {
                "speaker": "A",
                "text": "Smart move. Once you're on the same page as a team, things move way faster.",
                "ru": "Умный ход. Когда вся команда на одной волне, дело идёт гораздо быстрее."
            },
            {
                "speaker": "B",
                "text": "Totally. By Sunday noon everything fell into place, and our pitch went down really well with the judges. Still, I'm going to hit the sack at nine tonight—I'm running on empty!",
                "ru": "Абсолютно. К полудню воскресенья всё встало на свои места, и наша презентация отлично зашла жюри. И всё же сегодня я завалюсь спать в девять — сил вообще не осталось!"
            }
        ],
        "questions": [
            {
                "question": "В чём заключалась главная ошибка команды Лукаса в пятницу вечером?",
                "options": [
                    "Один из участников команды заболел и ушёл домой",
                    "Они поссорились из-за выбора языка программирования",
                    "Они забыли зарегистрироваться на хакатон вовремя",
                    "Они взяли слишком амбициозный объём функций для 48 часов"
                ],
                "correct_idx": 3,
                "explanation_ru": "Лукас использует идиому «we bit off more than we could chew» — они попытались сделать сразу распознавание голоса, карты и соцленту за 48 часов."
            },
            {
                "question": "Что помогло команде спасти проект в субботу?",
                "options": [
                    "Зои пришла и помогла им с дизайном интерфейса",
                    "Они нашли готовый код в интернете",
                    "Ментор посоветовал сузить масштаб, и они убрали соцленту",
                    "Организаторы продлили дедлайн на шесть часов"
                ],
                "correct_idx": 2,
                "explanation_ru": "Лукас рассказывает: «A mentor... told us to go back to the drawing board on the scope. We cut the social feed completely and focused on making the voice feature rock-solid»."
            },
            {
                "question": "Что означает фраза Лукаса «I'm going to hit the sack at nine tonight»?",
                "options": [
                    "Он хочет отпраздновать победу с командой в баре",
                    "Он собирается лечь спать рано, в девять вечера",
                    "Он пойдёт в спортзал снимать стресс",
                    "Он планирует доделывать код до девяти часов"
                ],
                "correct_idx": 1,
                "explanation_ru": "Идиома «hit the sack» означает «лечь спать», что подтверждается следующей фразой «I'm running on empty!» («сил вообще не осталось»)."
            }
        ]
    },
    "en_b2_passive_causative": {
        "title": "Launching a Hardware Prototype",
        "format": "💼 Созвон в команде",
        "cefr": "B2",
        "context_ru": "Виктория и Дэвид проводят короткий рабочий созвон по подготовке умного датчика к тестовому запуску.",
        "speakers": [
            {
                "id": "A",
                "name": "Victoria",
                "role": "Product manager (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "David",
                "role": "Hardware engineer (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Morning, David. Thanks for hopping on. Where are we with the sensor enclosures—have they been shipped from the workshop yet?",
                "ru": "Доброе утро, Дэвид. Спасибо, что подключился. Как дела с корпусами для датчиков — их уже отправили из мастерской?"
            },
            {
                "speaker": "B",
                "text": "Good news on that front: the final batch was inspected yesterday afternoon, and it's being couriered over as we speak. It should arrive before lunch.",
                "ru": "На этом фронте хорошие новости: финальную партию проверили вчера днём, и прямо сейчас её везёт курьер. Должна прийти до обеда."
            },
            {
                "speaker": "A",
                "text": "Brilliant. And did we manage to get the circuit boards recalibrated after last week's overheating issue?",
                "ru": "Отлично. А нам удалось откалибровать печатные платы заново после проблемы с перегревом на прошлой неделе?"
            },
            {
                "speaker": "B",
                "text": "We did. We had an external thermal lab test twenty units under load, and every single one stayed well below the safety limit.",
                "ru": "Да. Мы отдали двадцать образцов во внешнюю термолабораторию на тестирование под нагрузкой, и каждый из них остался намного ниже порога безопасности."
            },
            {
                "speaker": "A",
                "text": "That's a relief. What about the user manual? I remember it still needed to be translated into German and French.",
                "ru": "Какое облегчение. А что с инструкцией пользователя? Я помню, её ещё нужно было перевести на немецкий и французский."
            },
            {
                "speaker": "B",
                "text": "The German version has already been proofread, and we're having the French copy reviewed by a native technical writer tomorrow morning.",
                "ru": "Немецкую версию уже вычитали, а французский текст мы отдадим на проверку носителю языка, техническому писателю, завтра утром."
            },
            {
                "speaker": "A",
                "text": "Perfect. Just one snag—the packaging supplier says the recycled boxes won't be delivered until Thursday, which pushes our pilot launch back by forty-eight hours.",
                "ru": "Идеально. Только одна загвоздка — поставщик упаковки говорит, что коробки из переработанного картона доставят только в четверг, что сдвигает наш пилотный запуск на сорок восемь часов."
            },
            {
                "speaker": "B",
                "text": "Honestly, two extra days isn't the end of the world. We can use the buffer to get the companion app updated before the testers open their boxes.",
                "ru": "Честно говоря, два лишних дня — не конец света. Мы можем использовать этот запас, чтобы обновить приложение-компаньон до того, как тестировщики откроют коробки."
            }
        ],
        "questions": [
            {
                "question": "Кто проверял печатные платы после проблемы с перегревом?",
                "options": [
                    "Поставщик упаковки",
                    "Первые тестировщики пилотной партии",
                    "Внешняя термолаборатория",
                    "Сам Дэвид в офисной лаборатории"
                ],
                "correct_idx": 2,
                "explanation_ru": "Дэвид использует каузатив «have something done»: «We had an external thermal lab test twenty units under load»."
            },
            {
                "question": "Из-за чего пилотный запуск сдвигается на два дня?",
                "options": [
                    "Немецкий перевод инструкции не готов",
                    "Коробки из переработанного картона доставят только в четверг",
                    "Корпуса датчиков не прошли проверку качества",
                    "В приложении-компаньоне нашли критический баг"
                ],
                "correct_idx": 1,
                "explanation_ru": "Виктория сообщает: «the recycled boxes won't be delivered until Thursday, which pushes our pilot launch back by forty-eight hours»."
            },
            {
                "question": "Как Дэвид относится к двухдневной задержке?",
                "options": [
                    "Он боится, что клиенты отменят предзаказы",
                    "Он предлагает отправить устройства без коробок",
                    "Он недоволен и требует сменить поставщика",
                    "Он спокойно воспринимает её и предлагает использовать время для обновления приложения"
                ],
                "correct_idx": 3,
                "explanation_ru": "Дэвид отвечает конструктивно: «two extra days isn't the end of the world. We can use the buffer to get the companion app updated»."
            }
        ]
    },
    "en_b2_gerund_infinitive": {
        "title": "Rethinking How We Build Study Habits",
        "format": "📻 Интервью",
        "cefr": "B2",
        "context_ru": "Ведущая подкаста об образовании беседует с автором книги о привычках Крисом о том, почему люди бросают амбициозные планы.",
        "speakers": [
            {
                "id": "A",
                "name": "Megan",
                "role": "Podcast host (AU)",
                "accent": "en-AU",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Chris",
                "role": "Author & coach (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Chris, so many learners start the semester determined to study three hours a night, yet they end up giving up by week three. Why does that keep happening?",
                "ru": "Крис, так много студентов начинают семестр с решимостью заниматься по три часа каждый вечер, но в итоге сдаются к третьей неделе. Почему это постоянно происходит?"
            },
            {
                "speaker": "B",
                "text": "Because they rely on willpower instead of designing a routine they don't mind repeating. If you dread opening your textbook, you'll keep putting off starting until midnight.",
                "ru": "Потому что они полагаются на силу воли вместо того, чтобы выстроить рутину, которую не тяготит повторять. Если вы с ужасом открываете учебник, вы будете бесконечно откладывать начало до полуночи."
            },
            {
                "speaker": "A",
                "text": "I totally remember trying to force myself to read dense articles at 10 p.m. and rereading the same paragraph five times!",
                "ru": "Я прекрасно помню, как пыталась заставить себя читать сложные статьи в десять вечера и перечитывала один и тот же абзац по пять раз!"
            },
            {
                "speaker": "B",
                "text": "Exactly! Sometimes you just need to stop pushing through fatigue and take a short walk instead. Stopping to reset for ten minutes actually saves you an hour later.",
                "ru": "Вот именно! Иногда нужно просто перестать пробиваться сквозь усталость и вместо этого ненадолго прогуляться. Остановиться, чтобы перезагрузиться на десять минут, на деле экономит целый час позже."
            },
            {
                "speaker": "A",
                "text": "What about people who regret not starting earlier before big exams?",
                "ru": "А что насчёт тех, кто жалеет, что не начал готовиться раньше перед важными экзаменами?"
            },
            {
                "speaker": "B",
                "text": "I tell them to avoid beating themselves up over lost time. Try breaking the next task down into a fifteen-minute sprint—once you get used to starting small, momentum takes over.",
                "ru": "Я советую им не корить себя за потерянное время. Попробуйте разбить следующую задачу на пятнадцатиминутный спринт — как только привыкнете начинать с малого, инерция сделает своё дело."
            },
            {
                "speaker": "A",
                "text": "And do you recommend studying with music, or does that mean sacrificing concentration?",
                "ru": "А вы рекомендуете заниматься под музыку, или это означает жертвовать концентрацией?"
            },
            {
                "speaker": "B",
                "text": "Instrumental tracks are fine for repetitive drills, but if you're trying to grasp a complex proof or write an essay, lyrics tend to compete with your inner voice. Silence—or gentle rain noise—usually wins.",
                "ru": "Инструментальные треки подходят для однотипных упражнений, но если вы пытаетесь понять сложное доказательство или написать эссе, текст песен обычно конкурирует с вашим внутренним голосом. Тишина — или мягкий шум дождя — обычно побеждают."
            }
        ],
        "questions": [
            {
                "question": "В чём, по мнению Криса, главная причина провала жёстких планов вроде «учиться по 3 часа каждый вечер»?",
                "options": [
                    "Вечернее время вообще не подходит для обучения",
                    "У студентов не хватает учебных материалов",
                    "Они слишком часто делают перерывы на прогулку",
                    "Они опираются на силу воли, а не на комфортную повторяемую рутину"
                ],
                "correct_idx": 3,
                "explanation_ru": "Крис объясняет: «they rely on willpower instead of designing a routine they don't mind repeating»."
            },
            {
                "question": "Что Крис советует тем, кто сожалеет о потерянном времени перед экзаменами?",
                "options": [
                    "Отложить сложные темы на последнюю ночь",
                    "Перестать винить себя и начать с 15-минутного спринта",
                    "Заниматься исключительно в группе с однокурсниками",
                    "Удвоить ежедневную нагрузку, чтобы наверстать упущенное"
                ],
                "correct_idx": 1,
                "explanation_ru": "Он говорит: «avoid beating themselves up over lost time. Try breaking the next task down into a fifteen-minute sprint»."
            },
            {
                "question": "Какова позиция Криса относительно музыки во время учёбы?",
                "options": [
                    "Инструментальная музыка годится для простых тренировок, но для сложных задач лучше тишина или шум дождя",
                    "Любая музыка полностью разрушает концентрацию",
                    "Песни со словами помогают быстрее писать эссе",
                    "Он считает, что музыка влияет на всех одинаково положительно"
                ],
                "correct_idx": 0,
                "explanation_ru": "Крис различает задачи: «Instrumental tracks are fine for repetitive drills, but... lyrics tend to compete with your inner voice. Silence—or gentle rain noise—usually wins»."
            }
        ]
    },
    "en_b2_relative_participle": {
        "title": "Inside an Urban Vertical Farming Startup",
        "format": "📻 Интервью",
        "cefr": "B2",
        "context_ru": "Корреспондентка научного радио берёт интервью у сооснователя стартапа, выращивающего зелень в заброшенных городских складах.",
        "speakers": [
            {
                "id": "A",
                "name": "Grace",
                "role": "Science reporter (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Noah",
                "role": "Agri-tech founder (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Noah, we're standing inside an old printing warehouse in East London, which your team converted into a vertical farm two years ago. What made you pick this building?",
                "ru": "Ноа, мы стоим внутри старого типографского склада в Восточном Лондоне, который ваша команда два года назад переделала в вертикальную ферму. Почему вы выбрали именно это здание?"
            },
            {
                "speaker": "B",
                "text": "Mostly the ceiling height and the location. Situated less than three miles from forty local restaurants, the warehouse lets us deliver greens harvested the very same morning.",
                "ru": "В основном из-за высоты потолков и расположения. Находясь менее чем в трёх милях от сорока местных ресторанов, склад позволяет нам доставлять зелень, срезанную тем же самым утром."
            },
            {
                "speaker": "A",
                "text": "And looking at these glowing purple racks, how does the hydroponic setup actually work?",
                "ru": "А если посмотреть на эти светящиеся фиолетовые стеллажи — как на самом деле работает гидропонная система?"
            },
            {
                "speaker": "B",
                "text": "Instead of soil, the plants grow in trays fed by a mineral-rich water loop that recycles ninety-five percent of its moisture. Guided by real-time sensors, the LEDs adjust their spectrum depending on each crop's growth stage.",
                "ru": "Вместо почвы растения растут в лотках, питаемых замкнутым контуром воды с минералами, который повторно использует девяносто пять процентов влаги. Управляемые датчиками в реальном времени, светодиоды меняют спектр в зависимости от стадии роста каждой культуры."
            },
            {
                "speaker": "A",
                "text": "Critics often point to electricity costs, which can make indoor farming hard to scale profitably. How do you address that?",
                "ru": "Критики часто указывают на расходы на электроэнергию, из-за которых фермы в помещениях сложно масштабировать с прибылью. Как вы это решаете?"
            },
            {
                "speaker": "B",
                "text": "Fair criticism. Having negotiated a tariff tied to off-peak wind power, we run our brightest lighting cycles overnight, when energy prices drop dramatically.",
                "ru": "Справедливая критика. Договорившись о тарифе, привязанном к ночной ветровой энергии, мы запускаем самые яркие циклы освещения ночью, когда цены на электричество резко падают."
            },
            {
                "speaker": "A",
                "text": "Clever! Are there any crops that still don't make sense to grow indoors?",
                "ru": "Хитро! А есть культуры, которые всё ещё не имеет смысла выращивать в помещении?"
            },
            {
                "speaker": "B",
                "text": "Absolutely—staple grains like wheat or potatoes require far too much energy per calorie. Vertical farming works best for delicate herbs and leafy greens, whose shelf life normally suffers during long-distance shipping.",
                "ru": "Конечно — базовые культуры вроде пшеницы или картофеля требуют слишком много энергии на калорию. Вертикальное земледелие лучше всего подходит для нежной зелени и салатов, срок годности которых обычно страдает при дальней перевозке."
            }
        ],
        "questions": [
            {
                "question": "Как стартап Ноа снижает затраты на электроэнергию?",
                "options": [
                    "Они установили солнечные панели на крыше ресторанов",
                    "Они выращивают только тенелюбивые растения",
                    "Они работают по ночному тарифу ветровой энергии, когда электричество дешевле",
                    "Они вообще отказались от светодиодных ламп в пользу естественного света"
                ],
                "correct_idx": 2,
                "explanation_ru": "Ноа объясняет: «Having negotiated a tariff tied to off-peak wind power, we run our brightest lighting cycles overnight, when energy prices drop dramatically»."
            },
            {
                "question": "Какую долю воды система использует повторно?",
                "options": [
                    "Пятьдесят процентов",
                    "Девяносто пять процентов",
                    "Вода полностью заменяется каждый день",
                    "Около сорока процентов"
                ],
                "correct_idx": 1,
                "explanation_ru": "Ноа уточняет: «a mineral-rich water loop that recycles ninety-five percent of its moisture»."
            },
            {
                "question": "Почему Ноа считает невыгодным выращивать пшеницу или картофель в вертикальных фермах?",
                "options": [
                    "Местные рестораны не покупают эти продукты",
                    "Их срок годности слишком короткий",
                    "Их корни не могут расти без обычной почвы",
                    "Они требуют слишком много энергии в пересчёте на калорию"
                ],
                "correct_idx": 3,
                "explanation_ru": "Ноа говорит: «staple grains like wheat or potatoes require far too much energy per calorie»."
            }
        ]
    },
    "en_b2_conditionals": {
        "title": "What If We Had Taken the Other Internship?",
        "format": "🎙 Диалог",
        "cefr": "B2",
        "context_ru": "Амара и Джек пьют кофе после работы и размышляют о карьерных решениях, принятых прошлым летом.",
        "speakers": [
            {
                "id": "A",
                "name": "Amara",
                "role": "Junior data analyst (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Jack",
                "role": "Graduate engineer (AU)",
                "accent": "en-AU",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Jack, do you ever wonder what would have happened if you'd accepted that banking internship in Frankfurt instead of moving here?",
                "ru": "Джек, ты когда-нибудь задумывался, что бы случилось, если бы ты принял ту стажировку в банке во Франкфурте вместо переезда сюда?"
            },
            {
                "speaker": "B",
                "text": "Oh, all the time! If I'd taken that offer, I'd probably be earning more right now, sure—but I'd also be wearing a suit every day and working sixty-hour weeks.",
                "ru": "О, постоянно! Если бы я принял то предложение, сейчас я бы, конечно, зарабатывал больше — но при этом носил бы костюм каждый день и работал по шестьдесят часов в неделю."
            },
            {
                "speaker": "A",
                "text": "Ha, fair point! I remember how stressed you looked after the final interview. If you hadn't called your mentor that evening, you might have signed the contract just out of panic.",
                "ru": "Ха, резонно! Помню, каким дёрганым ты выглядел после финального собеседования. Если бы ты не позвонил своему ментору в тот вечер, мог бы подписать контракт просто с перепугу."
            },
            {
                "speaker": "B",
                "text": "You're not wrong. She told me, 'Unless a role teaches you skills you'll still want in three years, the salary bump isn't worth it.' Best advice I ever got.",
                "ru": "Ты права. Она сказала мне: «Если роль не даёт навыков, которые будут тебе нужны через три года, прибавка к зарплате того не стоит». Лучший совет, который я когда-либо получал."
            },
            {
                "speaker": "A",
                "text": "I wish I'd heard that before my first internship! Mine was mostly copy-pasting spreadsheets. If only I had asked more specific questions about the day-to-day work during the interview.",
                "ru": "Вот бы я услышала это до своей первой стажировки! Моя в основном сводилась к копированию таблиц. Если бы только я задала более конкретные вопросы о повседневных задачах на собеседовании."
            },
            {
                "speaker": "B",
                "text": "Still, if you hadn't struggled through those messy spreadsheets, you wouldn't have taught yourself Python to automate them—and that's literally what got you your current job!",
                "ru": "И всё же, если бы ты не намучилась с теми запутанными таблицами, ты бы не выучила Python сама, чтобы их автоматизировать — а именно это и принесло тебе нынешнюю работу!"
            },
            {
                "speaker": "A",
                "text": "True! Suppose they offer you a transfer to the Sydney office next year—would you go?",
                "ru": "Верно! Предположим, в следующем году тебе предложат перевод в сиднейский офис — поехал бы?"
            },
            {
                "speaker": "B",
                "text": "Provided I could stay on the same research team, I'd jump at the chance. Otherwise, I'd rather stay put and finish my Master's first.",
                "ru": "При условии, что я смогу остаться в той же исследовательской команде, я бы ухватился за этот шанс. В противном случае предпочёл бы остаться на месте и сначала закончить магистратуру."
            }
        ],
        "questions": [
            {
                "question": "Что убедило Джека отказаться от стажировки в банке во Франкфурте?",
                "options": [
                    "Ему не понравился город во время поездки",
                    "Амара уговорила его податься в её компанию",
                    "Совет ментора оценивать роль по долгосрочным навыкам, а не только по зарплате",
                    "Банк отозвал предложение в последний момент"
                ],
                "correct_idx": 2,
                "explanation_ru": "Джек цитирует ментора: «Unless a role teaches you skills you'll still want in three years, the salary bump isn't worth it»."
            },
            {
                "question": "Какую неожиданную пользу принесла Амаре её скучная первая стажировка?",
                "options": [
                    "Она познакомилась там со своим нынешним руководителем",
                    "Она заработала достаточно денег на переезд",
                    "Она получила отличные рекомендации в банк",
                    "Она самостоятельно освоила Python для автоматизации таблиц, что помогло получить текущую работу"
                ],
                "correct_idx": 3,
                "explanation_ru": "Джек напоминает: «you wouldn't have taught yourself Python to automate them—and that's literally what got you your current job!»."
            },
            {
                "question": "При каком условии Джек согласился бы на перевод в сиднейский офис?",
                "options": [
                    "Если ему повысят зарплату на 30%",
                    "Он категорически не хочет переезжать ни при каких условиях",
                    "Если он сможет остаться в той же исследовательской команде",
                    "Если компания оплатит ему магистратуру"
                ],
                "correct_idx": 2,
                "explanation_ru": "Джек ставит чёткое условие: «Provided I could stay on the same research team, I'd jump at the chance»."
            }
        ]
    },
    "en_b2_connectors": {
        "title": "Should Universities Allow AI Coding Assistants?",
        "format": "🎓 Семинар",
        "cefr": "B2",
        "context_ru": "Преподавательница факультета информатики и студент-старшекурсник спорят на семинаре о правилах использования ИИ-помощников в учебных заданиях.",
        "speakers": [
            {
                "id": "A",
                "name": "Dr. Helen Foster",
                "role": "CS lecturer (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Ryan",
                "role": "Undergraduate representative (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Ryan, before the faculty committee votes next week, I'd love to hear the student perspective. Should first-year courses ban AI coding assistants altogether?",
                "ru": "Райан, прежде чем комиссия факультета проголосует на следующей неделе, мне хотелось бы услышать позицию студентов. Стоит ли полностью запретить ИИ-помощников по коду на первом курсе?"
            },
            {
                "speaker": "B",
                "text": "Honestly, Dr. Foster, an outright ban feels unrealistic. Even though some students clearly misuse these tools to skip thinking, everyone knows they're already standard in industry.",
                "ru": "Честно говоря, доктор Фостер, полный запрет кажется нереалистичным. Хотя некоторые студенты явно злоупотребляют этими инструментами, чтобы не думать самим, все знают, что в индустрии они уже стали стандартом."
            },
            {
                "speaker": "A",
                "text": "I take your point about industry. Nevertheless, if a beginner relies on autocomplete to write a simple loop, they never build the mental model needed for debugging later on.",
                "ru": "Я принимаю ваш аргумент про индустрию. Тем не менее, если новичок полагается на автодополнение, чтобы написать простой цикл, у него так и не формируется ментальная модель, необходимая позже для отладки."
            },
            {
                "speaker": "B",
                "text": "That's true—on the one hand, you definitely need fundamentals first. On the other hand, banning AI on take-home assignments is nearly impossible to enforce fairly, whereas supervised lab exams test real skill.",
                "ru": "Это правда: с одной стороны, база точно нужна в первую очередь. С другой стороны, запрет ИИ в домашних заданиях почти невозможно честно проконтролировать, тогда как очные лабораторные экзамены проверяют реальные навыки."
            },
            {
                "speaker": "A",
                "text": "Interesting. So rather than policing homework, you'd shift more weight onto live coding checks and oral walkthroughs?",
                "ru": "Интересно. То есть вместо того чтобы ловить нарушителей в домашних работах, вы бы перенесли больший вес на живые проверки кода и устные разборы?"
            },
            {
                "speaker": "B",
                "text": "Exactly! Furthermore, we could design exercises where students actually audit AI-generated code for subtle bugs. Despite looking clean at first glance, generated solutions often miss edge cases.",
                "ru": "Именно! Более того, можно разработать упражнения, где студенты сами проверяют сгенерированный ИИ код на скрытые ошибки. Несмотря на то что на первый взгляд он выглядит аккуратно, сгенерированные решения часто упускают крайние случаи."
            },
            {
                "speaker": "A",
                "text": "That's a compelling compromise. Consequently, students would learn both how to write code from scratch and how to question machine output critically.",
                "ru": "Это убедительный компромисс. В результате студенты научились бы и писать код с нуля, и критически оценивать результат работы машины."
            },
            {
                "speaker": "B",
                "text": "Count me in if you want to pilot that format next semester—I think most students would actually appreciate clear rules instead of grey areas.",
                "ru": "Рассчитывайте на меня, если захотите опробовать такой формат в следующем семестре — думаю, большинство студентов оценят чёткие правила вместо серых зон."
            }
        ],
        "questions": [
            {
                "question": "Что больше всего беспокоит доктора Фостер в использовании ИИ-помощников первокурсниками?",
                "options": [
                    "Новички не формируют базовое понимание кода, нужное потом для отладки",
                    "Преподавателям приходится проверять слишком много длинных программ",
                    "ИИ-помощники не поддерживают учебный язык программирования",
                    "ИИ-инструменты стоят слишком дорого для университета"
                ],
                "correct_idx": 0,
                "explanation_ru": "Доктор Фостер отмечает: «if a beginner relies on autocomplete to write a simple loop, they never build the mental model needed for debugging later on»."
            },
            {
                "question": "Какое альтернативное упражнение предлагает Райан для учебного курса?",
                "options": [
                    "Давать студентам проверять код, написанный ИИ, на скрытые ошибки и крайние случаи",
                    "Разрешить ИИ только студентам с высокой успеваемостью",
                    "Полностью отменить все домашние задания",
                    "Заставлять студентов писать весь код только на бумаге"
                ],
                "correct_idx": 0,
                "explanation_ru": "Райан предлагает: «design exercises where students actually audit AI-generated code for subtle bugs... generated solutions often miss edge cases»."
            },
            {
                "question": "К какому итогу приходят собеседники в конце обсуждения?",
                "options": [
                    "Они договариваются перенести обсуждение на следующий год",
                    "Доктор Фостер считает компромисс убедительным, и Райан готов помочь с пилотным запуском",
                    "Они остаются при совершенно противоположных мнениях",
                    "Они решают вынести на голосование полный запрет ИИ на всех курсах"
                ],
                "correct_idx": 1,
                "explanation_ru": "Доктор Фостер называет идею «a compelling compromise», а Райан отвечает: «Count me in if you want to pilot that format next semester»."
            }
        ]
    },
    "en_b2_idioms": {
        "title": "Pivoting Two Days Before a Client Pitch",
        "format": "💼 Созвон в команде",
        "cefr": "B2",
        "context_ru": "Лорен и Нейтан созваниваются поздно вечером после того, как клиент неожиданно изменил требования перед ключевой презентацией.",
        "speakers": [
            {
                "id": "A",
                "name": "Lauren",
                "role": "Account lead (US)",
                "accent": "en-US",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Nathan",
                "role": "Lead UX designer (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Nathan, brace yourself—Meridian just threw us a massive curveball. Their new VP wants the mobile checkout redesigned before Thursday's pitch.",
                "ru": "Нейтан, держись — Meridian только что подкинули нам огромный сюрприз. Их новый вице-президент хочет переделать мобильное оформление заказа до презентации в четверг."
            },
            {
                "speaker": "B",
                "text": "Wait, Thursday as in forty-eight hours from now? You've got to be kidding me. We've been fine-tuning the desktop dashboard for three weeks!",
                "ru": "Погоди, в четверг — то есть через сорок восемь часов? Ты, должно быть, шутишь. Мы три недели вылизывали десктопную панель!"
            },
            {
                "speaker": "A",
                "text": "I know, it caught me completely off guard too. I tried to push back, but they insisted mobile conversion is the elephant in the room for their board.",
                "ru": "Знаю, меня это тоже застало врасплох. Я пыталась возразить, но они настояли, что мобильная конверсия — это слон в комнате, которого совет директоров не может игнорировать."
            },
            {
                "speaker": "B",
                "text": "Alright, no use crying over spilt milk. Let's think on our feet. If we pull out all the stops, we can build an interactive three-screen prototype instead of a full overhaul.",
                "ru": "Ладно, слезами горю не поможешь. Давай соображать на ходу. Если выложимся на полную, сможем собрать интерактивный прототип из трёх экранов вместо полной переработки."
            },
            {
                "speaker": "A",
                "text": "That could actually be a blessing in disguise—a focused three-screen demo might hit harder than twenty static slides.",
                "ru": "Возможно, нет худа без добра — сфокусированное демо из трёх экранов может произвести более сильное впечатление, чем двадцать статичных слайдов."
            },
            {
                "speaker": "B",
                "text": "Exactly, as long as we don't cut corners on usability testing. Can Maya run quick five-minute checks with three users tomorrow morning?",
                "ru": "Именно, лишь бы мы не халтурили на тестировании удобства. Майя сможет провести быстрые пятиминутные проверки с тремя пользователями завтра утром?"
            },
            {
                "speaker": "A",
                "text": "I'll clear her calendar first thing so she's not spread too thin. And I'll rewrite the pitch narrative tonight so we're singing from the same hymn sheet.",
                "ru": "Я с утра разгружу её календарь, чтобы она не разрывалась на части. А сама перепишу сценарий презентации сегодня вечером, чтобы мы выступали в унисон."
            },
            {
                "speaker": "B",
                "text": "Deal. Let's touch base at nine sharp tomorrow and see where the prototype stands.",
                "ru": "Договорились. Созвонимся завтра ровно в девять и посмотрим, на каком этапе прототип."
            }
        ],
        "questions": [
            {
                "question": "Какую неожиданную просьбу выдвинул клиент Meridian за два дня до презентации?",
                "options": [
                    "Перенести встречу на следующую неделю",
                    "Сократить бюджет проекта вдвое",
                    "Полностью отказаться от десктопной панели",
                    "Переделать мобильное оформление заказа"
                ],
                "correct_idx": 3,
                "explanation_ru": "Лорен сообщает: «Their new VP wants the mobile checkout redesigned before Thursday's pitch»."
            },
            {
                "question": "Какой практичный выход из ситуации предлагает Нейтан?",
                "options": [
                    "Пропустить тестирование, чтобы успеть к сроку",
                    "Сделать интерактивный прототип из трёх экранов вместо полной переделки",
                    "Отказаться от контракта с Meridian",
                    "Показать клиенту двадцать статичных слайдов"
                ],
                "correct_idx": 1,
                "explanation_ru": "Нейтан предлагает: «we can build an interactive three-screen prototype instead of a full overhaul», и отдельно настаивает не экономить на юзабилити-тестировании («as long as we don't cut corners on usability testing»)."
            },
            {
                "question": "Что Лорен берёт на себя, чтобы поддержать команду?",
                "options": [
                    "Она попросит совет директоров отложить встречу до пятницы",
                    "Она нарисует три мобильных экрана вместе с Нейтаном",
                    "Она разгрузит календарь Майи и перепишет сценарий презентации сегодня вечером",
                    "Она сама проведёт тесты с пользователями вместо Майи"
                ],
                "correct_idx": 2,
                "explanation_ru": "Лорен говорит: «I'll clear her calendar first thing... And I'll rewrite the pitch narrative tonight»."
            }
        ]
    },
    "en_lex_everyday_b2c1": {
        "title": "Catching Up After a Chaotic Week",
        "format": "🎙 Диалог",
        "cefr": "B2",
        "context_ru": "Тесса и Адам встречаются в субботу на рынке и делятся новостями после особенно насыщенной недели.",
        "speakers": [
            {
                "id": "A",
                "name": "Tessa",
                "role": "Architect (IE)",
                "accent": "en-IE",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Adam",
                "role": "Journalist (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Adam! I'm so glad we finally managed to grab a coffee. Honestly, this week has been an absolute whirlwind.",
                "ru": "Адам! Как я рада, что мы наконец выбрались на кофе. Честно говоря, эта неделя была сущим вихрем."
            },
            {
                "speaker": "B",
                "text": "Tell me about it—you look like you could do with a quiet weekend. What kept you so tied up?",
                "ru": "И не говори — по тебе видно, что тебе не помешают спокойные выходные. Что тебя так замотало?"
            },
            {
                "speaker": "A",
                "text": "Everything piled up at once. On Tuesday our boiler packed up in the middle of a cold snap, so I spent half the day chasing down a plumber while trying to prep for a client review.",
                "ru": "Всё навалилось разом. Во вторник у нас посреди заморозков накрылся бойлер, так что я полдня вызванивала сантехника, параллельно пытаясь подготовиться к согласованию с клиентом."
            },
            {
                "speaker": "B",
                "text": "Oh, brutal timing! Did you manage to get the heating sorted out in the end?",
                "ru": "Ох, ужасное совпадение! В итоге удалось починить отопление?"
            },
            {
                "speaker": "A",
                "text": "Thankfully yes—a neighbour recommended a brilliant local technician who squeezed us in on Wednesday night. How about you? Did that feature article get signed off?",
                "ru": "К счастью, да — соседка порекомендовала отличного местного мастера, который втиснул нас в график в среду вечером. А ты как? Тот большой репортаж утвердили?"
            },
            {
                "speaker": "B",
                "text": "It did, though the editor asked me to trim six hundred words at the last minute. I was pretty grumpy about it at first, to be honest, but once I cut the fluff, the piece read way sharper.",
                "ru": "Утвердили, хотя редактор в последний момент попросил сократить шестьсот слов. Если честно, сначала я был страшно раздражён, но как только убрал воду, текст стал читаться куда острее."
            },
            {
                "speaker": "A",
                "text": "Classic—it's always painful cutting your own darlings, yet it usually pays off. Any plans to unwind tonight?",
                "ru": "Классика — всегда больно резать собственные любимые абзацы, но обычно оно того стоит. Есть планы, как расслабиться сегодня вечером?"
            },
            {
                "speaker": "B",
                "text": "Nothing ambitious at all. I'm picking up fresh sourdough from that stall over there, making a huge pot of soup, and switching my phone onto airplane mode until Sunday morning.",
                "ru": "Ничего грандиозного. Куплю свежий хлеб на закваске в вон той лавке, сварю огромную кастрюлю супа и переведу телефон в авиарежим до утра воскресенья."
            }
        ],
        "questions": [
            {
                "question": "Что произошло у Тессы во вторник?",
                "options": [
                    "Во время похолодания сломался бойлер, и пришлось срочно искать сантехника",
                    "Соседка залила её квартиру",
                    "Она потеряла ключи от квартиры по дороге на работу",
                    "Клиент отменил встречу в последний момент"
                ],
                "correct_idx": 0,
                "explanation_ru": "Тесса рассказывает: «On Tuesday our boiler packed up in the middle of a cold snap, so I spent half the day chasing down a plumber»."
            },
            {
                "question": "Как изменилось отношение Адама к требованию редактора сократить статью?",
                "options": [
                    "Сначала он разозлился, но потом признал, что без лишнего статья стала лучше",
                    "Он до сих пор считает, что редактор испортил текст",
                    "Он сразу обрадовался, потому что не успевал дописать концовку",
                    "Он отказался сокращать текст и отдал статью в другое издание"
                ],
                "correct_idx": 0,
                "explanation_ru": "Адам признаётся: «I was pretty grumpy about it at first... but once I cut the fluff, the piece read way sharper»."
            },
            {
                "question": "Как Адам планирует провести субботний вечер?",
                "options": [
                    "Пойти на шумную вечеринку с коллегами из редакции",
                    "Помочь Тессе с ремонтом в квартире",
                    "Сварить суп, купить свежий хлеб и отключить телефон до утра",
                    "Дописать ещё одну статью до воскресенья"
                ],
                "correct_idx": 2,
                "explanation_ru": "Адам описывает спокойный план: «picking up fresh sourdough... making a huge pot of soup, and switching my phone onto airplane mode until Sunday morning»."
            }
        ]
    },
    "en_lex_study_life": {
        "title": "Escaping Procrastination and Exam Burnout",
        "format": "📻 Интервью",
        "cefr": "B2",
        "context_ru": "Прия ведёт университетское шоу о продуктивности и беседует со студентом-медиком Джейком о том, как он справился с выгоранием.",
        "speakers": [
            {
                "id": "A",
                "name": "Priya",
                "role": "Student radio host (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Jake",
                "role": "Fourth-year medical student (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Jake, you're known around campus for your super-organized revision system, yet you mentioned earlier that you hit a wall in your second year. What triggered it?",
                "ru": "Джейк, в кампусе ты известен своей сверхчёткой системой повторения к экзаменам, но раньше ты упоминал, что на втором курсе выгорел. Что стало причиной?"
            },
            {
                "speaker": "B",
                "text": "Classic perfectionism, honestly. I treated every single lecture note like it had to be colour-coded and spotless. I was putting in ten-hour library days, yet barely retaining anything.",
                "ru": "Честно говоря, классический перфекционизм. Я относился к каждому конспекту так, будто он должен быть идеально оформлен и раскрашен маркерами. Я проводил в библиотеке по десять часов, но почти ничего не запоминал."
            },
            {
                "speaker": "A",
                "text": "And when you feel overwhelmed like that, procrastination sneaks right in, doesn't it?",
                "ru": "И когда чувствуешь такую перегрузку, прокрастинация тут как тут, правда?"
            },
            {
                "speaker": "B",
                "text": "100 percent! I'd sit down to study anatomy and somehow spend forty minutes reorganizing my desk or watching study-vlog videos—basically productive procrastination.",
                "ru": "На все сто! Я садился учить анатомию и непонятным образом тратил сорок минут на наведение порядка на столе или просмотр влогов про учёбу — по сути, «продуктивная прокрастинация»."
            },
            {
                "speaker": "A",
                "text": "Ha, we've all been there! What actually helped you break the cycle?",
                "ru": "Ха, все мы там были! Что на самом деле помогло тебе разорвать этот круг?"
            },
            {
                "speaker": "B",
                "text": "Two things. First, I ditched passive rereading and switched to active recall—closing the book and testing myself with flashcards right after each lecture. It feels harder in the moment, so you can't zone out.",
                "ru": "Две вещи. Во-первых, я бросил пассивное перечитывание и перешёл на активное припоминание — закрывал учебник и проверял себя карточками сразу после лекции. В моменте это ощущается сложнее, зато невозможно «отключиться»."
            },
            {
                "speaker": "A",
                "text": "And the second shift?",
                "ru": "А второе изменение?"
            },
            {
                "speaker": "B",
                "text": "Setting a hard shutdown time at 7 p.m. Once I knew my evenings were genuinely off-limits for studying, I stopped dragging tasks out all afternoon and actually slept seven hours a night.",
                "ru": "Жёсткое время завершения учёбы в семь вечера. Как только я понял, что вечера по-настоящему закрыты для учёбы, я перестал растягивать задачи на весь день и наконец стал спать по семь часов."
            }
        ],
        "questions": [
            {
                "question": "Что Джейк называет «продуктивной прокрастинацией»?",
                "options": [
                    "Составление карточек сразу после лекции",
                    "Короткие прогулки между учебными блоками",
                    "Сон по семь часов перед экзаменом",
                    "Уборку стола и просмотр влогов об учёбе вместо самой подготовки"
                ],
                "correct_idx": 3,
                "explanation_ru": "Джейк приводит конкретный пример: «spend forty minutes reorganizing my desk or watching study-vlog videos—basically productive procrastination»."
            },
            {
                "question": "Почему Джейк считает активное припоминание (active recall) эффективнее перечитывания?",
                "options": [
                    "Оно требует усилий в процессе, поэтому мозг не «отключается»",
                    "Оно позволяет делать красивые цветные конспекты",
                    "Его можно совмещать с просмотром видео",
                    "Оно занимает меньше пяти минут в день"
                ],
                "correct_idx": 0,
                "explanation_ru": "Джейк объясняет: «It feels harder in the moment, so you can't zone out»."
            },
            {
                "question": "Какой эффект дало правило заканчивать учёбу ровно в 19:00?",
                "options": [
                    "Он стал проводить больше времени в библиотеке по выходным",
                    "Его оценки по анатомии сначала немного упали",
                    "Ему пришлось вставать в пять утра, чтобы всё успеть",
                    "Он перестал растягивать задачи на весь день и наладил сон"
                ],
                "correct_idx": 3,
                "explanation_ru": "Джейк рассказывает: «I stopped dragging tasks out all afternoon and actually slept seven hours a night»."
            }
        ]
    },
    "en_c1_inversion": {
        "title": "Why the Open-Source Breakthrough Caught Everyone Off Guard",
        "format": "📻 Интервью",
        "cefr": "C1",
        "context_ru": "Технологическая обозревательница обсуждает с аналитиком отрасли Маркусом неожиданный успех открытой языковой модели, созданной небольшой лабораторией.",
        "speakers": [
            {
                "id": "A",
                "name": "Eleanor",
                "role": "Tech columnist (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Marcus",
                "role": "AI industry analyst (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Marcus, rarely have I seen an entire sector rethink its roadmap overnight the way it did after NovaLab released its open weights last Monday. Did you see this coming?",
                "ru": "Маркус, редко мне доводилось видеть, чтобы целая отрасль за одну ночь пересматривала свои планы так, как это случилось после того, как NovaLab выложила открытые веса в прошлый понедельник. Вы ожидали этого?"
            },
            {
                "speaker": "B",
                "text": "Not at this speed, no. Little did most investors realize how close a lean twenty-person team was to matching proprietary models at a tenth of the training cost.",
                "ru": "Не с такой скоростью, нет. Большинство инвесторов даже не подозревало, насколько близко компактная команда из двадцати человек подошла к уровню закрытых моделей за десятую часть стоимости обучения."
            },
            {
                "speaker": "A",
                "text": "What actually enabled them to pull it off? Was it just cleverer hardware engineering?",
                "ru": "Что на самом деле позволило им этого добиться? Дело лишь в более хитрой инженерной работе с железом?"
            },
            {
                "speaker": "B",
                "text": "Not only did they optimize their GPU cluster communication, but they also curated a dramatically cleaner training dataset. No sooner had independent labs reproduced their benchmarks than the sceptics went quiet.",
                "ru": "Они не только оптимизировали обмен данными в GPU-кластере, но и собрали значительно более чистый датасет для обучения. Едва независимые лаборатории воспроизвели их результаты на бенчмарках, как скептики замолчали."
            },
            {
                "speaker": "A",
                "text": "Still, some policy experts warn about safety. Under no circumstances, they argue, should frontier-level capabilities be released without third-party red-teaming.",
                "ru": "Тем не менее некоторые эксперты по регулированию предупреждают о безопасности. Ни при каких обстоятельствах, утверждают они, нельзя выпускать передовые возможности без независимого стресс-тестирования."
            },
            {
                "speaker": "B",
                "text": "And that's a serious debate. Only by funding public evaluation institutes can regulators keep pace without stifling academic openness.",
                "ru": "И это серьёзная дискуссия. Только финансируя государственные институты оценки, регуляторы смогут поспевать за прогрессом, не душа при этом академическую открытость."
            },
            {
                "speaker": "A",
                "text": "Where does this leave the giant cloud providers?",
                "ru": "И в каком положении это оставляет гигантских облачных провайдеров?"
            },
            {
                "speaker": "B",
                "text": "Were they to rely purely on locking customers into closed APIs, their margins would erode quickly. Seldom has the advantage shifted so fast from raw compute budgets to product reliability and workflow integration.",
                "ru": "Если бы они полагались исключительно на привязку клиентов к закрытым API, их маржа быстро бы просела. Редко преимущество так стремительно смещалось от грубых бюджетов на вычисления к надёжности продукта и интеграции в рабочие процессы."
            }
        ],
        "questions": [
            {
                "question": "Какие два фактора, по словам Маркуса, позволили NovaLab добиться прорыва при гораздо меньших затратах?",
                "options": [
                    "Оптимизация связи в GPU-кластере и значительно более чистый датасет",
                    "Отказ от открытых бенчмарков и сокращение команды",
                    "Партнёрство с крупным облачным провайдером",
                    "Государственные гранты и покупка более новых чипов"
                ],
                "correct_idx": 0,
                "explanation_ru": "Маркус использует инверсию «Not only...»: «Not only did they optimize their GPU cluster communication, but they also curated a dramatically cleaner training dataset»."
            },
            {
                "question": "Как Маркус предлагает решать проблему безопасности открытых моделей, не вредя науке?",
                "options": [
                    "Полностью запретить публикацию весов моделей",
                    "Финансировать публичные институты независимой оценки моделей",
                    "Обязать все стартапы объединиться с корпорациями",
                    "Отложить любые релизы на три года"
                ],
                "correct_idx": 1,
                "explanation_ru": "Он подчёркивает: «Only by funding public evaluation institutes can regulators keep pace without stifling academic openness»."
            },
            {
                "question": "В чём, по прогнозу Маркуса, теперь заключается главное конкурентное преимущество для крупных компаний?",
                "options": [
                    "В максимальном бюджете на вычислительные мощности",
                    "В жёсткой привязке клиентов к закрытым API",
                    "В найме аналитиков из академических лабораторий",
                    "В надёжности продукта и качестве интеграции в рабочие процессы"
                ],
                "correct_idx": 3,
                "explanation_ru": "Маркус подводит итог: «Seldom has the advantage shifted so fast from raw compute budgets to product reliability and workflow integration»."
            }
        ]
    },
    "en_c1_cleft_emphasis": {
        "title": "Diagnosing Why User Retention Dropped",
        "format": "💼 Созвон в команде",
        "cefr": "C1",
        "context_ru": "Клэр и Виктор разбирают падение удержания пользователей в новом релизе мобильного приложения и ищут истинную причину проблемы.",
        "speakers": [
            {
                "id": "A",
                "name": "Claire",
                "role": "Head of Analytics (CA)",
                "accent": "en-CA",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Victor",
                "role": "Engineering Lead (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Victor, I've finished digging through the cohort data from version 4.2, and the culprit isn't what marketing assumed.",
                "ru": "Виктор, я закончила копаться в когортных данных версии 4.2, и виновник совсем не тот, о котором думал маркетинг."
            },
            {
                "speaker": "B",
                "text": "Wait—so it wasn't the new pricing tier that drove the seven-day churn?",
                "ru": "Погоди — значит, семидневный отток вызвал не новый тарифный план?"
            },
            {
                "speaker": "A",
                "text": "No, that's the surprise! It was the mandatory onboarding questionnaire—not the pricing screen—that caused almost forty percent of sign-ups to bail before reaching the home feed.",
                "ru": "Нет, в этом-то и сюрприз! Именно обязательная анкета при онбординге, а не экран с тарифами, заставила почти сорок процентов новых пользователей закрыть приложение до главного экрана."
            },
            {
                "speaker": "B",
                "text": "Hold on, we only added six questions! What surprises me is that our beta testers didn't flag any friction with it.",
                "ru": "Постой, мы же добавили всего шесть вопросов! Что меня удивляет, так это то, что бета-тестеры вообще не отметили с ней никаких трудностей."
            },
            {
                "speaker": "A",
                "text": "Well, beta testers already cared about the product. What new users want in the first thirty seconds is to see the app do something useful—they don't want to fill out a mini tax form.",
                "ru": "Ну, бета-тестерам продукт уже был интересен. А чего хотят новые пользователи в первые тридцать секунд, так это увидеть, как приложение делает что-то полезное — они не хотят заполнять мини-налоговую декларацию."
            },
            {
                "speaker": "B",
                "text": "Ouch, fair call. All we need to do on the engineering side is make those preference questions skippable and defer them until after a user's first completed session.",
                "ru": "Больно, но справедливо. Всё, что нам нужно сделать со стороны разработки, — сделать эти вопросы о предпочтениях пропускаемыми и отложить их до завершения первой сессии."
            },
            {
                "speaker": "A",
                "text": "Exactly. And it's the mobile Android build where the drop-off is steepest, because the keyboard overlaps the 'Continue' button on smaller screens.",
                "ru": "Именно. И именно в мобильной сборке под Android падение самое резкое, потому что на небольших экранах клавиатура перекрывает кнопку «Продолжить»."
            },
            {
                "speaker": "B",
                "text": "Ah—now that explains the spike! What I'll do is ship a hotfix for the Android layout today and put the skippable onboarding behind an A/B test by Friday.",
                "ru": "А, вот это всё объясняет! Я сегодня же выпущу хотфикс для вёрстки на Android, а к пятнице запущу пропускаемый онбординг через A/B-тест."
            }
        ],
        "questions": [
            {
                "question": "Что на самом деле вызвало падение удержания пользователей в версии 4.2?",
                "options": [
                    "Новый платный тарифный план",
                    "Медленная загрузка главного экрана",
                    "Отсутствие уведомлений в первые семь дней",
                    "Обязательная анкета при первом входе, которую нельзя пропустить"
                ],
                "correct_idx": 3,
                "explanation_ru": "Клэр выделяет причину с помощью cleft-конструкции: «It was the mandatory onboarding questionnaire—not the pricing screen—that caused almost forty percent of sign-ups to bail»."
            },
            {
                "question": "Почему проблема осталась незамеченной на этапе бета-тестирования, по мнению Клэр?",
                "options": [
                    "Тестирование проводилось только на планшетах",
                    "Аналитика не собирала данные с бета-версии",
                    "Бета-тестеры уже были мотивированы продуктом, в отличие от новых пользователей",
                    "Бета-тестеры вообще не видели анкету"
                ],
                "correct_idx": 2,
                "explanation_ru": "Клэр поясняет: «beta testers already cared about the product. What new users want in the first thirty seconds is to see the app do something useful»."
            },
            {
                "question": "Какую дополнительную техническую проблему обнаружили на Android?",
                "options": [
                    "Экранная клавиатура перекрывала кнопку «Продолжить» на маленьких экранах",
                    "A/B-тест не работал на старых версиях ОС",
                    "Вопросы анкеты отображались на другом языке",
                    "Приложение вылетало при оплате подписки"
                ],
                "correct_idx": 0,
                "explanation_ru": "Клэр уточняет: «it's the mobile Android build where the drop-off is steepest, because the keyboard overlaps the 'Continue' button on smaller screens»."
            }
        ]
    },
    "en_c1_reported_hedging": {
        "title": "Evaluating Bold Claims in Sleep Science",
        "format": "🎓 Семинар",
        "cefr": "C1",
        "context_ru": "Профессор психологии и аспирант разбирают на семинаре громкую статью о влиянии носимых трекеров сна на когнитивные показатели.",
        "speakers": [
            {
                "id": "A",
                "name": "Prof. Catherine Ward",
                "role": "Cognitive neuroscientist (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Simon",
                "role": "PhD candidate (AU)",
                "accent": "en-AU",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Simon, you read the viral wearable-sleep paper for today's seminar. How convincingly do the authors back up their headline claim that tracking boosts memory by twenty percent?",
                "ru": "Саймон, вы прочитали к сегодняшнему семинару нашумевшую статью о трекерах сна. Насколько убедительно авторы подкрепляют громкий заголовок о том, что трекинг улучшает память на двадцать процентов?"
            },
            {
                "speaker": "B",
                "text": "Honestly, Professor, the press release seems to have overstated the findings considerably. In the paper itself, the authors merely suggest that regular feedback may be associated with slightly more consistent bedtimes.",
                "ru": "Честно говоря, профессор, пресс-релиз, похоже, существенно преувеличил результаты. В самой статье авторы лишь предполагают, что регулярная обратная связь может быть связана с чуть более стабильным временем отхода ко сну."
            },
            {
                "speaker": "A",
                "text": "That's a classic gap between a study and its media coverage. Did they control for the fact that people who buy sleep rings might already be unusually health-conscious?",
                "ru": "Классический разрыв между исследованием и его освещением в СМИ. Они учли тот факт, что люди, покупающие умные кольца для сна, возможно, уже и так особенно внимательно относятся к здоровью?"
            },
            {
                "speaker": "B",
                "text": "Only partially. They acknowledged that self-selection bias could have skewed the results, yet they didn't include a randomized control group wearing inactive devices.",
                "ru": "Лишь частично. Они признали, что смещение самоотбора могло исказить результаты, однако не включили рандомизированную контрольную группу с неактивными устройствами."
            },
            {
                "speaker": "A",
                "text": "Mm, without a placebo arm, any causal claim is shaky at best. What about the anxiety angle—wasn't there an earlier clinical report warning about 'orthosomnia'?",
                "ru": "М-м, без плацебо-группы любые заявления о причинно-следственной связи в лучшем случае шатки. А как насчёт тревожности — разве не выходил ранее клинический отчёт, предупреждавший об «ортосомнии»?"
            },
            {
                "speaker": "B",
                "text": "Right! Clinicians have observed that obsessing over nightly sleep scores appears to worsen insomnia in a subset of perfectionist users. One researcher even argued that consumer trackers tend to misclassify light restlessness as deep wakefulness.",
                "ru": "Верно! Клиницисты заметили, что зацикленность на ночных баллах сна, по-видимому, усугубляет бессонницу у части пользователей-перфекционистов. Один исследователь даже утверждал, что потребительские трекеры склонны ошибочно классифицировать лёгкое беспокойство как полноценное бодрствование."
            },
            {
                "speaker": "A",
                "text": "So if you were summarizing this literature for your thesis review, how would you frame the takeaway?",
                "ru": "Итак, если бы вы резюмировали эту литературу для обзора в диссертации, как бы вы сформулировали вывод?"
            },
            {
                "speaker": "B",
                "text": "I'd say the current evidence tentatively supports wearables as a habit-awareness tool, while cautioning that claims of direct cognitive enhancement remain largely unproven.",
                "ru": "Я бы сказал, что текущие данные осторожно поддерживают использование трекеров как инструмента осознания привычек, одновременно предупреждая, что заявления о прямом улучшении когнитивных функций остаются в значительной степени недоказанными."
            }
        ],
        "questions": [
            {
                "question": "В чём главное расхождение между пресс-релизом и самой научной статьёй, по словам Саймона?",
                "options": [
                    "Пресс-релиз заявил о росте памяти на 20%, тогда как в статье лишь осторожно говорится о связи с более стабильным режимом сна",
                    "В статье использовались данные о детях, а в пресс-релизе — о взрослых",
                    "Статья вообще не изучала память участников",
                    "Авторы статьи позже отозвали публикацию"
                ],
                "correct_idx": 0,
                "explanation_ru": "Саймон отмечает: «the press release seems to have overstated the findings considerably. In the paper itself, the authors merely suggest that regular feedback may be associated with slightly more consistent bedtimes»."
            },
            {
                "question": "Какой методологический недостаток исследования выделяют собеседники?",
                "options": [
                    "Слишком короткий срок наблюдения — всего две ночи",
                    "Статистические расчёты содержали арифметические ошибки",
                    "Отсутствие рандомизированной контрольной группы (плацебо-группы)",
                    "Участники не знали, как заряжать устройства"
                ],
                "correct_idx": 2,
                "explanation_ru": "Саймон указывает, что авторы «didn't include a randomized control group wearing inactive devices», и профессор добавляет: «without a placebo arm, any causal claim is shaky at best»."
            },
            {
                "question": "К какому взвешенному выводу приходит Саймон в конце семинара?",
                "options": [
                    "Трекеры сна вредны и должны быть запрещены врачами",
                    "Трекеры доказанно повышают память у всех категорий пользователей",
                    "Трекеры могут быть полезны для отслеживания привычек, но прямое улучшение когнитивных функций не доказано",
                    "Необходимо полностью отказаться от исследований сна с помощью носимых устройств"
                ],
                "correct_idx": 2,
                "explanation_ru": "Саймон аккуратно формулирует вывод (hedging): «the current evidence tentatively supports wearables as a habit-awareness tool, while cautioning that claims of direct cognitive enhancement remain largely unproven»."
            }
        ]
    },
    "en_c1_idioms_collocations": {
        "title": "Choosing Between a Seed-Stage Startup and Big Tech",
        "format": "📻 Интервью",
        "cefr": "C1",
        "context_ru": "Ведущая карьерного подкаста Наоми беседует с инженерным директором Алистером о плюсах и рисках работы в раннем стартапе и крупной корпорации.",
        "speakers": [
            {
                "id": "A",
                "name": "Naomi",
                "role": "Tech career podcaster (US)",
                "accent": "en-US",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Alistair",
                "role": "VP of Engineering (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Alistair, you've spent five years at a tech giant and five years building a seed-stage startup from scratch. When graduates ask which path to pick first, what's your honest take?",
                "ru": "Алистер, вы провели пять лет в техногиганте и пять лет, строя стартап посевной стадии с нуля. Когда выпускники спрашивают, какой путь выбрать первым, каков ваш честный ответ?"
            },
            {
                "speaker": "B",
                "text": "It boils down to what kind of learning curve you can stomach. At a large firm, you inherit battle-tested engineering practices and structured mentorship, whereas at a twelve-person startup you're thrown in at the deep end from day one.",
                "ru": "Всё сводится к тому, какую кривую обучения вы готовы выдержать. В крупной компании вы получаете проверенные временем инженерные практики и выстроенное наставничество, тогда как в стартапе из двенадцати человек вас с первого дня бросают в самую гущу событий."
            },
            {
                "speaker": "A",
                "text": "People often romanticize startup equity, though. Doesn't the financial trade-off catch young engineers off guard?",
                "ru": "Однако люди часто романтизируют опционы в стартапах. Разве финансовый компромисс не застаёт молодых инженеров врасплох?"
            },
            {
                "speaker": "B",
                "text": "All the time. You have to take paper valuations with a pinch of salt—most early-stage options never turn into life-changing payouts. On the flip side, the breadth of ownership you gain can fast-track your career by years.",
                "ru": "Постоянно. К «бумажным» оценкам нужно относиться со скепсисом — большинство ранних опционов так и не превращаются в судьбоносные выплаты. С другой стороны, широта ответственности, которую вы получаете, способна ускорить карьеру на годы."
            },
            {
                "speaker": "A",
                "text": "What's the biggest misconception about big tech, then?",
                "ru": "А какое тогда самое большое заблуждение о крупных IT-компаниях?"
            },
            {
                "speaker": "B",
                "text": "That you're just a tiny cog doing mindless maintenance. In reality, tackling systems at massive scale poses fascinating architectural challenges—though navigating internal red tape can certainly test your patience.",
                "ru": "Что вы там просто крошечный винтик, занятый скучной поддержкой. На деле работа с системами гигантского масштаба ставит увлекательные архитектурные задачи — хотя продираться через внутреннюю бюрократию действительно непросто для нервов."
            },
            {
                "speaker": "A",
                "text": "If someone is genuinely torn between two strong offers right now, what's the tie-breaker?",
                "ru": "Если кто-то прямо сейчас разрывается между двумя сильными офферами, что должно стать решающим фактором?"
            },
            {
                "speaker": "B",
                "text": "Look closely at your direct manager, not the brand name on the door. A great manager who gives candid feedback and room to grow will outweigh almost any perk on paper.",
                "ru": "Присмотритесь внимательно к вашему непосредственному руководителю, а не к громкому названию на вывеске. Отличный менеджер, дающий честную обратную связь и пространство для роста, перевесит почти любые бонусы на бумаге."
            }
        ],
        "questions": [
            {
                "question": "О чём Алистер предупреждает выпускников в связи с опционами (equity) в ранних стартапах?",
                "options": [
                    "Стартапы перестали выдавать опционы младшим инженерам",
                    "К «бумажным» оценкам стоит относиться скептически, так как большинство опционов не приносят крупных выплат",
                    "Их облагают слишком высоким налогом сразу при найме",
                    "Опционы всегда выгоднее, чем зарплата в крупной корпорации"
                ],
                "correct_idx": 1,
                "explanation_ru": "Алистер говорит: «take paper valuations with a pinch of salt—most early-stage options never turn into life-changing payouts»."
            },
            {
                "question": "Какой миф о работе в больших IT-корпорациях развенчивает Алистер?",
                "options": [
                    "Что инженеры там выполняют лишь скучную однообразную поддержку как «винтики»",
                    "Что там хорошо поставлено наставничество",
                    "Что там слишком много внутренней бюрократии",
                    "Что корпорации не нанимают выпускников без опыта"
                ],
                "correct_idx": 0,
                "explanation_ru": "Он опровергает стереотип «That you're just a tiny cog doing mindless maintenance», указывая на «fascinating architectural challenges» на большом масштабе (при этом бюрократию он как раз признаёт реальным минусом)."
            },
            {
                "question": "Что Алистер считает главным решающим критерием при выборе между двумя сильными офферами?",
                "options": [
                    "Пакет дополнительных льгот и размер опциона",
                    "Качество непосредственного менеджера и его способность давать честную обратную связь",
                    "Громкое имя компании в резюме",
                    "Количество сотрудников в инженерном отделе"
                ],
                "correct_idx": 1,
                "explanation_ru": "Алистер советует: «Look closely at your direct manager, not the brand name on the door. A great manager who gives candid feedback and room to grow will outweigh almost any perk on paper»."
            }
        ]
    },
    "en_lex_career_it": {
        "title": "Post-Mortem on a Production Latency Spike",
        "format": "💼 Созвон в команде",
        "cefr": "C1",
        "context_ru": "Двое бэкенд-инженеров разбирают причины ночного всплеска задержек в продакшене и согласовывают план предотвращения сбоев.",
        "speakers": [
            {
                "id": "A",
                "name": "Elena",
                "role": "Staff Backend Engineer (US)",
                "accent": "en-US",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Kieran",
                "role": "Site Reliability Engineer (IE)",
                "accent": "en-IE",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Thanks for jumping into the post-mortem early, Kieran. First off, huge credit to the on-call team for rolling back the deployment in under twelve minutes last night.",
                "ru": "Спасибо, что рано подключился к постмортему, Киран. Прежде всего, огромный респект дежурной команде за то, что откатили релиз меньше чем за двенадцать минут прошлой ночью."
            },
            {
                "speaker": "B",
                "text": "Appreciate that, Elena. Honestly, the rollback was the easy part—pinning down why p99 latency tripled right after the release took a bit more digging.",
                "ru": "Ценю, Елена. Честно говоря, откат был самой простой частью — куда больше времени ушло на то, чтобы точно выяснить, почему p99-задержка утроилась сразу после релиза."
            },
            {
                "speaker": "A",
                "text": "Walk me through the root cause. Was it the new caching middleware we merged on Tuesday?",
                "ru": "Проведи меня по первопричине. Дело было в новом кэширующем слое, который мы вмержили во вторник?"
            },
            {
                "speaker": "B",
                "text": "Surprisingly, no—the cache hit rate stayed rock-solid. What actually triggered the bottleneck was a seemingly harmless database migration that dropped a composite index on the orders table.",
                "ru": "Как ни странно, нет — процент попаданий в кэш оставался железным. Реальным узким местом стала внешне безобидная миграция базы данных, которая удалила составной индекс в таблице заказов."
            },
            {
                "speaker": "A",
                "text": "Wait—how did that slip past our staging environment?",
                "ru": "Постой — как это прошло мимо нашего стейджинга?"
            },
            {
                "speaker": "B",
                "text": "Because staging only holds fifty thousand synthetic rows, so a full table scan completed in milliseconds. Against forty million live records in production, though, queries started queueing up and exhausting the connection pool.",
                "ru": "Потому что на стейджинге всего пятьдесят тысяч синтетических строк, так что полное сканирование таблицы выполнялось за миллисекунды. А вот на сорока миллионах реальных записей в продакшене запросы начали вставать в очередь и исчерпали пул соединений."
            },
            {
                "speaker": "A",
                "text": "Crystal clear. So for our action items, let's add an automated query-plan check in CI that blocks any migration introducing sequential scans on core tables.",
                "ru": "Предельно ясно. Тогда в план действий добавим автоматическую проверку плана запросов в CI, которая блокирует любую миграцию, вызывающую последовательное сканирование ключевых таблиц."
            },
            {
                "speaker": "B",
                "text": "Love that. I'll also schedule a quarterly anonymized snapshot refresh for staging so our load tests actually mirror production scale—and remember, let's keep the write-up strictly blameless.",
                "ru": "Отличная идея. Я также настрою ежеквартальное обновление анонимизированного снапшота для стейджинга, чтобы нагрузочные тесты реально отражали масштаб продакшена — и помни, оформляем отчёт строго без поиска виноватых."
            }
        ],
        "questions": [
            {
                "question": "Что стало истинной причиной троекратного роста задержки (p99 latency) в продакшене?",
                "options": [
                    "Миграция базы данных, удалившая составной индекс в таблице заказов",
                    "Атака на серверы с сорока миллионами запросов",
                    "Сбой нового кэширующего слоя, добавленного во вторник",
                    "Слишком долгий откат релиза дежурной командой"
                ],
                "correct_idx": 0,
                "explanation_ru": "Киран объясняет: «What actually triggered the bottleneck was a seemingly harmless database migration that dropped a composite index on the orders table»."
            },
            {
                "question": "Почему ошибку не удалось заметить на тестовом окружении (staging)?",
                "options": [
                    "На стейджинге использовалась другая система управления базами данных",
                    "Мониторинг задержек на стейджинге был отключён",
                    "На стейджинге не запускали эту миграцию",
                    "Там было всего 50 тысяч строк, поэтому полное сканирование проходило мгновенно"
                ],
                "correct_idx": 3,
                "explanation_ru": "Киран поясняет: «staging only holds fifty thousand synthetic rows, so a full table scan completed in milliseconds»."
            },
            {
                "question": "Какие две профилактические меры согласовали Елена и Киран?",
                "options": [
                    "Автоматическую проверку планов запросов в CI и регулярное обновление анонимизированных данных на стейджинге",
                    "Уволить автора миграции и отключить составные индексы",
                    "Запретить ночные релизы и увеличить размер кэша",
                    "Перенести таблицу заказов на другой сервер"
                ],
                "correct_idx": 0,
                "explanation_ru": "Елена предлагает «an automated query-plan check in CI», а Киран добавляет «a quarterly anonymized snapshot refresh for staging»."
            }
        ]
    },
    "en_lex_debate_c1": {
        "title": "Should Congestion Pricing Replace City-Centre Parking?",
        "format": "📻 Интервью",
        "cefr": "C1",
        "context_ru": "В радиодебатах урбанистка Фиона и представитель малого бизнеса Джулиан спорят о введении платного въезда в центр города.",
        "speakers": [
            {
                "id": "A",
                "name": "Fiona",
                "role": "Urban transport economist (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Julian",
                "role": "Small-business association spokesperson (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Julian, let's look at the numbers from cities that actually introduced congestion pricing—Stockholm, Milan, London. Within a year, peak traffic fell by nearly twenty percent and bus speeds jumped noticeably.",
                "ru": "Джулиан, давайте посмотрим на цифры из городов, которые реально ввели плату за въезд в часы пик — Стокгольм, Милан, Лондон. За год трафик в час пик упал почти на двадцать процентов, а скорость автобусов заметно выросла."
            },
            {
                "speaker": "B",
                "text": "I don't dispute the traffic drop, Fiona. My concern is who bears the brunt of a flat daily charge. A wealthy executive shrugs off fifteen euros, whereas a self-employed plumber or a nurse working night shifts gets squeezed.",
                "ru": "Я не оспариваю снижение трафика, Фиона. Меня беспокоит, на кого ложится основное бремя единого дневного сбора. Обеспеченный руководитель легко отмахнётся от пятнадцати евро, тогда как самозанятый сантехник или медсестра на ночных сменах оказываются в тисках."
            },
            {
                "speaker": "A",
                "text": "That's a legitimate equity concern, which is why serious proposals exempt off-peak night shifts and offer rebates for low-income commuters. What often gets overlooked, though, is that lower-income residents are disproportionately bus riders—so faster, cleaner transit actually benefits them most.",
                "ru": "Это обоснованный вопрос справедливости, поэтому серьёзные проекты освобождают ночные смены вне часа пик и предлагают скидки малообеспеченным пассажирам. Но часто упускают из виду, что жители с невысоким доходом непропорционально чаще ездят на автобусах — так что более быстрый и чистый транспорт приносит наибольшую пользу именно им."
            },
            {
                "speaker": "B",
                "text": "Maybe in the long run, provided the public transport alternatives exist first! Right now, our outer suburbs have trains every forty minutes. Asking people to ditch their cars before upgrading rail frequency feels like putting the cart before the horse.",
                "ru": "Возможно, в долгосрочной перспективе — при условии, что сначала появятся достойные альтернативы общественного транспорта! Прямо сейчас в дальних пригородах поезда ходят раз в сорок минут. Просить людей отказаться от машин до того, как участят поезда, — значит ставить телегу впереди лошади."
            },
            {
                "speaker": "A",
                "text": "Fair enough—sequencing matters enormously. In Stockholm, the city ran a seven-month trial paired with nearly two hundred extra buses before putting the scheme to a public referendum.",
                "ru": "Справедливо — последовательность шагов имеет огромное значение. В Стокгольме город провёл семимесячный эксперимент, добавив почти двести дополнительных автобусов, прежде чем выносить схему на городской референдум."
            },
            {
                "speaker": "B",
                "text": "Now, a time-limited trial with ring-fenced transit funding is something our members could at least sit down and negotiate. What alienates voters is a permanent tax whose revenue vanishes into a general budget.",
                "ru": "А вот ограниченный по времени эксперимент с целевым финансированием транспорта — это то, что наши участники хотя бы готовы обсудить за столом переговоров. Избирателей отталкивает постоянный налог, доходы от которого растворяются в общем бюджете."
            },
            {
                "speaker": "A",
                "text": "On that we're completely aligned: every euro collected needs to be transparently earmarked for buses, trams, and safe cycling lanes—otherwise public trust collapses overnight.",
                "ru": "В этом мы полностью сходимся: каждый собранный евро должен прозрачно направляться на автобусы, трамваи и безопасные велодорожки — иначе доверие общества рухнет в одночасье."
            },
            {
                "speaker": "B",
                "text": "Exactly. Prove the buses actually show up on time, and you'll win over far more sceptics than any poster campaign ever will.",
                "ru": "Именно. Докажите, что автобусы действительно приходят вовремя, и вы убедите куда больше скептиков, чем любая рекламная кампания."
            }
        ],
        "questions": [
            {
                "question": "В чём заключается главное возражение Джулиана против единого сбора за въезд в центр?",
                "options": [
                    "Он считает, что единый сбор несправедливо бьёт по работникам со средним и низким доходом при слабом общественном транспорте в пригородах",
                    "Он опасается, что сбор приведёт к закрытию автобусных маршрутов",
                    "Он не верит, что плата за въезд вообще снижает пробки",
                    "Он выступает за полный запрет личных автомобилей в городе"
                ],
                "correct_idx": 0,
                "explanation_ru": "Джулиан указывает на неравномерную нагрузку («who bears the brunt of a flat daily charge... a self-employed plumber or a nurse») и редкие поезда из пригородов («every forty minutes»)."
            },
            {
                "question": "Какой пример приводит Фиона, чтобы показать удачную последовательность внедрения реформы?",
                "options": [
                    "Лондон сразу ввёл постоянный тариф без референдума",
                    "Милан отменил налог через год после протестов",
                    "Стокгольм провёл 7-месячный эксперимент с ~200 дополнительными автобусами перед референдумом",
                    "Все города сначала полностью отменили плату за проезд в метро"
                ],
                "correct_idx": 2,
                "explanation_ru": "Фиона приводит пример Стокгольма: «the city ran a seven-month trial paired with nearly two hundred extra buses before putting the scheme to a public referendum»."
            },
            {
                "question": "По какому пункту оба участника дебатов полностью соглашаются в конце?",
                "options": [
                    "Въезд должен быть платным даже в ночное время",
                    "Рекламные кампании эффективнее пробных запусков",
                    "Все собранные средства должны прозрачно и целевым образом идти на развитие транспорта",
                    "Малому бизнесу нужно полностью запретить доставку в центр"
                ],
                "correct_idx": 2,
                "explanation_ru": "Фиона и Джулиан сходятся на том, что доходы должны быть строго целевыми («ring-fenced transit funding» / «transparently earmarked for buses, trams, and safe cycling lanes»)."
            }
        ]
    },
    "jku_ai_ml": {
        "title": "Debugging Overfitting on a Small Medical Dataset",
        "format": "🎓 Семинар",
        "cefr": "C1",
        "context_ru": "На практическом семинаре по машинному обучению в JKU преподавательница и студент разбирают, почему нейросеть плохо обобщает на тестовой выборке.",
        "speakers": [
            {
                "id": "A",
                "name": "Dr. Sarah Lindner",
                "role": "ML Seminar Instructor (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Alex",
                "role": "AI Bachelor student (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Alex, let's pull up your training curves from this week's chest X-ray lab. Your training accuracy hits ninety-nine percent by epoch fifteen, yet validation accuracy stalls at seventy-one. What's your diagnosis?",
                "ru": "Алекс, давай откроем твои кривые обучения с лабораторной этой недели по рентгену грудной клетки. Точность на обучении достигает девяноста девяти процентов уже к пятнадцатой эпохе, а на валидации застревает на семидесяти одном. Какой твой диагноз?"
            },
            {
                "speaker": "B",
                "text": "Classic overfitting, right? I fine-tuned a pretty heavy ResNet backbone on only eighteen hundred labelled scans, so the network is basically memorizing patient-specific noise instead of learning pathology features.",
                "ru": "Классическое переобучение, верно? Я дообучал довольно тяжёлую архитектуру ResNet всего на тысяче восьмистах размеченных снимках, так что сеть, по сути, зазубривает шум конкретных пациентов вместо признаков патологии."
            },
            {
                "speaker": "A",
                "text": "Spot on. Before you throw more regularization at it, though, check one subtle thing: how did you split your training and validation sets?",
                "ru": "В точку. Но прежде чем накидывать больше регуляризации, проверь одну тонкую вещь: как ты разделил обучающую и валидационную выборки?"
            },
            {
                "speaker": "B",
                "text": "Wait... I used a random image-level split! Oh no—some patients have three or four follow-up X-rays in the dataset, so the same patient could appear in both train and validation!",
                "ru": "Подождите... Я использовал случайное разбиение по отдельным изображениям! О нет — у некоторых пациентов в датасете по три-четыре повторных снимка, значит, один и тот же пациент мог попасть и в обучение, и в валидацию!"
            },
            {
                "speaker": "A",
                "text": "Aha—patient-level data leakage! That means your real generalization score is probably even lower than seventy-one percent once you group by patient ID.",
                "ru": "Ага — утечка данных на уровне пациентов! Это значит, что твоя реальная способность к обобщению, вероятно, даже ниже семидесяти одного процента, как только ты сгруппируешь выборку по ID пациента."
            },
            {
                "speaker": "B",
                "text": "Yikes, glad we caught that now. Once I fix the split, should I freeze the early convolutional layers and add mild spatial augmentations?",
                "ru": "Ой, хорошо, что поймали это сейчас. После того как я исправлю разбиение, стоит заморозить ранние свёрточные слои и добавить умеренные пространственные аугментации?"
            },
            {
                "speaker": "A",
                "text": "Yes—freeze the stem first, use modest rotations and contrast jitter, and be careful with horizontal flips since heart position is anatomically asymmetric.",
                "ru": "Да — сначала заморозь начальные слои, используй умеренные повороты и небольшие сдвиги контрастности, и будь осторожен с горизонтальным отражением, ведь расположение сердца анатомически асимметрично."
            },
            {
                "speaker": "B",
                "text": "Oh, great catch on the horizontal flips! I'll also switch to early stopping monitored on validation AUROC instead of raw accuracy, since the positive class is imbalanced.",
                "ru": "О, отличное замечание насчёт горизонтальных отражений! Я также переключусь на раннюю остановку по валидационному AUROC вместо обычной точности, поскольку положительный класс несбалансирован."
            }
        ],
        "questions": [
            {
                "question": "Какую скрытую ошибку в подготовке данных обнаружил Алекс во время разбора?",
                "options": [
                    "Он обучал модель слишком мало эпох",
                    "Из-за случайного разбиения по снимкам рентгены одного пациента попали одновременно в обучение и валидацию",
                    "Он перепутал метки классов в тестовой выборке",
                    "Он забыл нормализовать яркость пикселей"
                ],
                "correct_idx": 1,
                "explanation_ru": "Алекс осознаёт утечку данных: «some patients have three or four follow-up X-rays... so the same patient could appear in both train and validation!»."
            },
            {
                "question": "Почему доктор Линднер предупреждает об осторожности с горизонтальным отражением (horizontal flips)?",
                "options": [
                    "Оно нарушает анатомическую асимметрию расположения сердца на снимке",
                    "Оно делает метрику AUROC некорректной",
                    "Оно слишком сильно замедляет обучение на GPU",
                    "Библиотека аугментаций не поддерживает его для рентгенов"
                ],
                "correct_idx": 0,
                "explanation_ru": "Преподавательница объясняет: «be careful with horizontal flips since heart position is anatomically asymmetric»."
            },
            {
                "question": "Почему Алекс решает отслеживать раннюю остановку по AUROC вместо обычной точности (accuracy)?",
                "options": [
                    "ResNet не поддерживает оптимизацию accuracy",
                    "AUROC быстрее вычисляется после каждой эпохи",
                    "Профессор запретил использовать accuracy в отчётах",
                    "Положительный класс в датасете несбалансирован"
                ],
                "correct_idx": 3,
                "explanation_ru": "Алекс поясняет: «monitored on validation AUROC instead of raw accuracy, since the positive class is imbalanced»."
            }
        ]
    },
    "jku_math": {
        "title": "Why Eigenvalues and Gradients Matter in Deep Learning",
        "format": "🎓 Семинар",
        "cefr": "C1",
        "context_ru": "На консультации после лекции по математике для ИИ профессор Рид и студентка Лена обсуждают связь линейной алгебры и матанализа с обучением нейросетей.",
        "speakers": [
            {
                "id": "A",
                "name": "Prof. Martin Reid",
                "role": "Applied Mathematics Professor (UK)",
                "accent": "en-GB",
                "gender": "male"
            },
            {
                "id": "B",
                "name": "Lena",
                "role": "AI Master's student (CA)",
                "accent": "en-CA",
                "gender": "female"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Come on in, Lena. You wanted to go over Problem 4 from the linear algebra sheet—the one connecting spectral radius to gradient flow?",
                "ru": "Заходи, Лена. Ты хотела разобрать четвёртую задачу из листка по линейной алгебре — ту, что связывает спектральный радиус с потоком градиентов?"
            },
            {
                "speaker": "B",
                "text": "Yes! I can compute the eigenvalues algebraically, no problem, but I'm still hazy on why a single eigenvalue above one causes such chaos in a deep recurrent network.",
                "ru": "Да! Я без проблем считаю собственные значения алгебраически, но всё ещё смутно понимаю, почему одно-единственное собственное значение больше единицы вызывает такой хаос в глубокой рекуррентной сети."
            },
            {
                "speaker": "A",
                "text": "Picture multiplying the same weight matrix by a vector fifty times in a row during backpropagation through time. Along the eigenvector corresponding to an eigenvalue of, say, 1.2, the signal gets scaled by 1.2 to the fiftieth power.",
                "ru": "Представь, что ты умножаешь одну и ту же матрицу весов на вектор пятьдесят раз подряд при обратном распространении ошибки во времени. Вдоль собственного вектора с собственным значением, скажем, 1,2 сигнал масштабируется в 1,2 в пятидесятой степени."
            },
            {
                "speaker": "B",
                "text": "Oh! That's over nine thousand—so gradients explode exponentially! And if the largest eigenvalue is below one, say 0.8, the product collapses towards zero and gradients vanish.",
                "ru": "О! Это больше девяти тысяч — значит, градиенты взрываются экспоненциально! А если наибольшее собственное значение меньше единицы, скажем 0,8, произведение схлопывается к нулю и градиенты затухают."
            },
            {
                "speaker": "A",
                "text": "Exactly! That's why initialization schemes like orthogonal or Xavier initialization aim to keep the Jacobian's singular values hovering close to one.",
                "ru": "Именно! Поэтому схемы инициализации вроде ортогональной или Ксавье стремятся удерживать сингулярные значения якобиана вблизи единицы."
            },
            {
                "speaker": "B",
                "text": "That clicks so much better now. And how does the Hessian tie into choosing a learning rate for gradient descent?",
                "ru": "Теперь это укладывается в голове намного яснее. А как гессиан связан с выбором шага обучения (learning rate) для градиентного спуска?"
            },
            {
                "speaker": "A",
                "text": "The Hessian's eigenvalues measure the curvature of the loss landscape along each direction. When the ratio between the largest and smallest curvature—the condition number—is huge, you have a narrow valley where plain gradient descent bounces back and forth across the steep walls.",
                "ru": "Собственные значения гессиана измеряют кривизну ландшафта функции потерь вдоль каждого направления. Когда отношение максимальной кривизны к минимальной — число обусловленности — огромно, возникает узкий овраг, где обычный градиентный спуск мечется туда-сюда между крутыми стенками."
            },
            {
                "speaker": "B",
                "text": "And that's why momentum or Adam helps—they damp those steep oscillations while keeping steady progress along the flat direction!",
                "ru": "И именно поэтому помогают импульс (momentum) или Adam — они гасят эти резкие колебания, сохраняя стабильное продвижение вдоль пологого направления!"
            }
        ],
        "questions": [
            {
                "question": "Что происходит с градиентом в глубокой рекуррентной сети, если собственное значение матрицы весов немного больше 1 (например, 1,2)?",
                "options": [
                    "Матрица становится необратимой",
                    "Оптимизатор автоматически обнуляет шаг обучения",
                    "Градиент быстро обнуляется из-за затухания",
                    "При многократном умножении сигнал растёт экспоненциально, вызывая взрыв градиентов"
                ],
                "correct_idx": 3,
                "explanation_ru": "Профессор и Лена выводят: «the signal gets scaled by 1.2 to the fiftieth power... so gradients explode exponentially!»."
            },
            {
                "question": "Что характеризует число обусловленности (condition number) гессиана в контексте обучения?",
                "options": [
                    "Отношение максимальной и минимальной кривизны ландшафта функции потерь",
                    "Процент нулевых весов после инициализации",
                    "Количество слоёв в нейронной сети",
                    "Число эпох до сходимости модели"
                ],
                "correct_idx": 0,
                "explanation_ru": "Профессор объясняет: «the ratio between the largest and smallest curvature—the condition number—is huge, you have a narrow valley»."
            },
            {
                "question": "Зачем нужны методы вроде momentum или Adam при плохо обусловленном ландшафте потерь?",
                "options": [
                    "Чтобы сделать все собственные значения матрицы равными нулю",
                    "Чтобы полностью отказаться от вычисления градиентов",
                    "Чтобы уменьшить размер обучающего датасета",
                    "Чтобы гасить колебания поперёк крутых стенок и ровно двигаться вдоль пологого направления"
                ],
                "correct_idx": 3,
                "explanation_ru": "Лена верно резюмирует: «they damp those steep oscillations while keeping steady progress along the flat direction!»."
            }
        ]
    },
    "jku_stats": {
        "title": "Simpson's Paradox and Choosing the Right Evaluation Metric",
        "format": "🎓 Семинар",
        "cefr": "C1",
        "context_ru": "На семинаре по прикладной статистике преподавательница и студент разбирают противоречивые результаты A/B-теста нового образовательного сервиса.",
        "speakers": [
            {
                "id": "A",
                "name": "Dr. Rebecca Cole",
                "role": "Statistics lecturer (US)",
                "accent": "en-US",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Tobias",
                "role": "Data Science student (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Tobias, walk the seminar through your A/B test case study. At first glance, Version B won overall with a six-percent higher completion rate—so why did you advise against shipping it?",
                "ru": "Тобиас, расскажи семинару о своём кейсе с A/B-тестом. На первый взгляд, версия B победила в целом с показателем завершаемости на шесть процентов выше — почему же ты посоветовал не выкатывать её?"
            },
            {
                "speaker": "B",
                "text": "Because when I stratified the users into beginners and advanced learners, Version A actually beat Version B in both subgroups separately!",
                "ru": "Потому что когда я разделил пользователей на новичков и продвинутых учащихся, версия A на самом деле обошла версию B в обеих подгруппах по отдельности!"
            },
            {
                "speaker": "A",
                "text": "Textbook Simpson's paradox! How did the aggregate trend flip direction like that?",
                "ru": "Хрестоматийный парадокс Симпсона! Как суммарный тренд смог развернуться в противоположную сторону?"
            },
            {
                "speaker": "B",
                "text": "Turns out a logging bug routed eighty percent of advanced users—who already finish lessons at a much higher rate—into Version B, while beginners mostly landed in Version A.",
                "ru": "Выяснилось, что баг в распределении трафика направил восемьдесят процентов продвинутых пользователей — которые и так завершают уроки гораздо чаще — в версию B, тогда как новички в основном попадали в версию A."
            },
            {
                "speaker": "A",
                "text": "Brilliant detective work. A sample-ratio mismatch check would have flagged that randomization failure right away. Now, what about the p-value everyone got excited about?",
                "ru": "Блестящая детективная работа. Проверка несоответствия долей выборки сразу бы подсветила этот сбой рандомизации. А что насчёт p-value, которому все так обрадовались?"
            },
            {
                "speaker": "B",
                "text": "Right—with two hundred thousand sessions, even a tiny 0.2-percent difference looks statistically significant at p below 0.001, even though it's practically meaningless for users.",
                "ru": "Точно — при двухстах тысячах сессий даже крошечная разница в 0,2 процента выглядит статистически значимой при p меньше 0,001, хотя на практике для пользователей она ничего не значит."
            },
            {
                "speaker": "A",
                "text": "Always report confidence intervals and effect sizes alongside p-values! And one last question: for a fraud-detection classifier where only 0.5 percent of transactions are fraudulent, would you optimize accuracy?",
                "ru": "Всегда приводи доверительные интервалы и величину эффекта рядом с p-value! И последний вопрос: для классификатора мошенничества, где лишь 0,5 процента транзакций мошеннические, ты бы стал оптимизировать accuracy?"
            },
            {
                "speaker": "B",
                "text": "Never! A trivial model predicting 'not fraud' every time gets 99.5 percent accuracy while catching zero fraudsters. I'd track precision-recall AUC and tune the decision threshold based on the cost of false negatives versus false positives.",
                "ru": "Никогда! Примитивная модель, всегда отвечающая «не мошенничество», даст 99,5 процента точности, не поймав ни одного мошенника. Я бы отслеживал площадь под кривой precision-recall и подбирал порог решения исходя из цены ложноотрицательных и ложноположительных срабатываний."
            }
        ],
        "questions": [
            {
                "question": "Почему версия B показала более высокий общий результат, хотя проиграла версии A и среди новичков, и среди продвинутых?",
                "options": [
                    "Из-за бага в распределении трафика 80% продвинутых пользователей попали в версию B",
                    "Продвинутые пользователи проходили тесты по два раза",
                    "Выборка была слишком маленькой для надёжных выводов",
                    "Новички не смогли открыть версию B на телефонах"
                ],
                "correct_idx": 0,
                "explanation_ru": "Тобиас вскрывает причину парадокса Симпсона: «a logging bug routed eighty percent of advanced users... into Version B, while beginners mostly landed in Version A»."
            },
            {
                "question": "В чём подвох низкого p-value (< 0.001) при выборке в 200 тысяч сессий, по словам Тобиаса?",
                "options": [
                    "При большой выборке p-value перестаёт вычисляться корректно",
                    "Низкое p-value доказывает наличие парадокса Симпсона",
                    "Даже микроскопическая разница в 0,2% становится статистически значимой, не имея практической ценности",
                    "Оно означает, что нулевая гипотеза верна на 99,9%"
                ],
                "correct_idx": 2,
                "explanation_ru": "Тобиас объясняет разницу между статистической и практической значимостью: «even a tiny 0.2-percent difference looks statistically significant at p below 0.001, even though it's practically meaningless»."
            },
            {
                "question": "Какой подход предлагает Тобиас для задачи обнаружения мошенничества с долей положительного класса 0,5%?",
                "options": [
                    "Отказаться от классификации в пользу случайного выбора",
                    "Использовать precision-recall AUC и настраивать порог с учётом стоимости ошибок первого и второго рода",
                    "Оптимизировать обычную accuracy, чтобы достичь 99,5%",
                    "Удалить 99% нормальных транзакций и проверять только p-value"
                ],
                "correct_idx": 1,
                "explanation_ru": "Он говорит: «I'd track precision-recall AUC and tune the decision threshold based on the cost of false negatives versus false positives»."
            }
        ]
    },
    "jku_algo_ds": {
        "title": "Trading Memory for Speed in a Graph Routing Engine",
        "format": "💼 Созвон в команде",
        "cefr": "C1",
        "context_ru": "Майя и Оуэн обсуждают оптимизацию алгоритма поиска маршрутов для приложения общественного транспорта.",
        "speakers": [
            {
                "id": "A",
                "name": "Maya",
                "role": "Algorithms Engineer (US)",
                "accent": "en-US",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Owen",
                "role": "Systems Architect (UK)",
                "accent": "en-GB",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Owen, I profiled our city transit router on the full Austrian rail and bus graph, and worst-case shortest-path queries are still taking four hundred milliseconds.",
                "ru": "Оуэн, я профилировала наш маршрутизатор общественного транспорта на полном графе поездов и автобусов Австрии, и в худшем случае запросы кратчайшего пути всё ещё занимают четыреста миллисекунд."
            },
            {
                "speaker": "B",
                "text": "Ouch—we need to stay under fifty milliseconds for live autocomplete. Are we still running plain Dijkstra with a binary heap?",
                "ru": "Больно — нам нужно укладываться в пятьдесят миллисекунд для живого автодополнения. Мы всё ещё гоняем обычный алгоритм Дейкстры на двоичной куче?"
            },
            {
                "speaker": "A",
                "text": "Yep, plain Dijkstra expands nearly the whole country before reaching a cross-border destination. Switching to A-star with a haversine distance heuristic cuts explored nodes by about sixty percent, though.",
                "ru": "Ага, обычный Дейкстра обходит почти всю страну, прежде чем добраться до приграничного пункта. Правда, переход на A-star с эвристикой гаверсинуса сокращает число просмотренных узлов примерно на шестьдесят процентов."
            },
            {
                "speaker": "B",
                "text": "Nice improvement, just make sure your heuristic stays admissible—if you divide straight-line distance by anything slower than the fastest high-speed train, A-star might miss the optimal route.",
                "ru": "Отличное улучшение, только убедись, что эвристика остаётся допустимой (admissible) — если делить расстояние по прямой на скорость меньше скорости самого быстрого скоростного поезда, A-star может упустить оптимальный маршрут."
            },
            {
                "speaker": "A",
                "text": "Good call—I'll divide by the top Railjet speed so it never overestimates remaining travel time. What if we still want sub-ten-millisecond latency?",
                "ru": "Верное замечание — поделю на максимальную скорость Railjet, чтобы эвристика никогда не завышала оставшееся время в пути. А что если нам всё же захочется задержку меньше десяти миллисекунд?"
            },
            {
                "speaker": "B",
                "text": "Then we're looking at a classic space-time trade-off: precompute landmark distances or contraction hierarchies offline, and hold the shortcut edges in RAM.",
                "ru": "Тогда перед нами классический компромисс памяти и времени: заранее предвычислить расстояния до опорных узлов или contraction hierarchies в офлайне и держать короткие рёбра в оперативной памяти."
            },
            {
                "speaker": "A",
                "text": "Wait—how much extra RAM does that eat, and what happens when a live train delay invalidates an edge weight?",
                "ru": "Постой — сколько дополнительной оперативной памяти это съест, и что произойдёт, когда задержка поезда в реальном времени изменит вес ребра?"
            },
            {
                "speaker": "B",
                "text": "Contraction hierarchies rebuild slowly when weights change frequently, whereas a small set of sixteen landmarks only adds about forty megabytes and adapts cleanly to live delays. Let's benchmark the landmark heuristic first before adding complexity.",
                "ru": "Contraction hierarchies медленно перестраиваются при частой смене весов, тогда как небольшой набор из шестнадцати опорных узлов добавит всего около сорока мегабайт и аккуратно адаптируется к живым задержкам. Давай сначала проведём бенчмарк эвристики опорных узлов, прежде чем усложнять архитектуру."
            }
        ],
        "questions": [
            {
                "question": "Какую ошибку предупреждает избежать Оуэн при настройке эвристики для алгоритма A-star?",
                "options": [
                    "Использование слишком большого количества оперативной памяти",
                    "Завышение оценки оставшегося времени в пути, из-за чего алгоритм может пропустить оптимальный маршрут",
                    "Игнорирование автобусных маршрутов внутри городов",
                    "Отказ от двоичной кучи в пользу линейного массива"
                ],
                "correct_idx": 1,
                "explanation_ru": "Оуэн напоминает про допустимость эвристики: «if you divide straight-line distance by anything slower than the fastest high-speed train, A-star might miss the optimal route»."
            },
            {
                "question": "Почему Оуэн предпочитает начать с 16 опорных узлов (landmarks), а не с contraction hierarchies?",
                "options": [
                    "Опорные узлы гарантируют точную задержку в 400 миллисекунд",
                    "Опорные узлы требуют всего ~40 МБ памяти и лучше справляются с частыми изменениями весов из-за задержек поездов",
                    "Contraction hierarchies вообще не работают на графах железных дорог",
                    "Contraction hierarchies невозможно предвычислить заранее"
                ],
                "correct_idx": 1,
                "explanation_ru": "Оуэн сравнивает оба подхода: «Contraction hierarchies rebuild slowly when weights change frequently, whereas a small set of sixteen landmarks only adds about forty megabytes and adapts cleanly to live delays»."
            },
            {
                "question": "Какова целевая задержка маршрутизатора для функции живого автодополнения?",
                "options": [
                    "Менее 50 миллисекунд",
                    "Ровно 16 миллисекунд",
                    "Около двух секунд",
                    "Менее 400 миллисекунд"
                ],
                "correct_idx": 0,
                "explanation_ru": "Оуэн формулирует требование в начале разговора: «we need to stay under fifty milliseconds for live autocomplete»."
            }
        ]
    },
    "jku_academic": {
        "title": "Tightening the Introduction and Discussion of a Paper",
        "format": "🎓 Семинар",
        "cefr": "C1",
        "context_ru": "Научная руководительница и магистрант редактируют черновик статьи перед подачей на международную конференцию по ИИ.",
        "speakers": [
            {
                "id": "A",
                "name": "Prof. Evelyn Shaw",
                "role": "Thesis Supervisor (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Daniel",
                "role": "Master's researcher (AU)",
                "accent": "en-AU",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Daniel, I've gone through your draft for the workshop deadline. The experiments are solid, but your introduction takes nearly two columns before stating what problem you're actually solving.",
                "ru": "Дэниел, я прочитала твой черновик к дедлайну воркшопа. Эксперименты добротные, но введение занимает почти две колонки, прежде чем ты вообще формулируешь, какую проблему решаешь."
            },
            {
                "speaker": "B",
                "text": "Ah, I was worried reviewers might think I skipped background context if I didn't summarize the whole history of graph neural networks first.",
                "ru": "Ах, я боялся, что рецензенты решат, будто я пропустил контекст, если не перескажу сначала всю историю графовых нейросетей."
            },
            {
                "speaker": "A",
                "text": "Trust your readers—they already know what a GNN is! Use the classic four-move funnel: establish the niche in two sentences, pinpoint the exact gap in prior work, state your hypothesis, and list three concrete contributions with bold lead-ins.",
                "ru": "Доверяй читателям — они уже знают, что такое GNN! Используй классическую четырёхшаговую воронку: задай нишу в двух предложениях, точно обозначь пробел в прежних работах, сформулируй гипотезу и перечисли три конкретных вклада с жирными заголовками."
            },
            {
                "speaker": "B",
                "text": "Got it—that'll free up half a page too. What did you make of the Discussion section? I wasn't sure if I sounded too defensive about our baseline results.",
                "ru": "Понял — заодно освободится полстраницы. А что вы скажете про раздел Discussion? Я не был уверен, не звучу ли я слишком оборонительно насчёт результатов на бейзлайне."
            },
            {
                "speaker": "A",
                "text": "A touch, yes. Right now you write 'our method outperforms all previous approaches' in the abstract, yet in Table 2 it trails the transformer baseline on dense graphs. Reviewers will pounce on that mismatch.",
                "ru": "Чуть-чуть, да. Сейчас в аннотации ты пишешь «наш метод превосходит все предыдущие подходы», однако в таблице 2 он уступает трансформерному бейзлайну на плотных графах. Рецензенты мгновенно уцепятся за это несоответствие."
            },
            {
                "speaker": "B",
                "text": "Fair point! So I should narrow the claim to sparse graphs under tight memory budgets, and explicitly explain why dense graphs favour full attention?",
                "ru": "Справедливо! Значит, мне стоит сузить утверждение до разреженных графов при жёстких ограничениях по памяти и явно объяснить, почему на плотных графах выигрывает полное внимание?"
            },
            {
                "speaker": "A",
                "text": "Precisely. Candidly discussing boundary conditions doesn't weaken a paper—it signals scientific maturity and pre-empts half the reviewer critiques.",
                "ru": "Именно так. Честный разбор границ применимости не ослабляет статью — он показывает научную зрелость и заранее снимает половину замечаний рецензентов."
            },
            {
                "speaker": "B",
                "text": "That makes complete sense. I'll revise the abstract, tighten the intro funnel, and add a dedicated Limitations subsection before Friday's submission.",
                "ru": "Абсолютно логично. Я перепишу аннотацию, сожму воронку во введении и добавлю отдельный подраздел Limitations до подачи в пятницу."
            }
        ],
        "questions": [
            {
                "question": "В чём состоит главная претензия профессора Шоу к введению (Introduction) в черновике Дэниела?",
                "options": [
                    "В нём вообще нет списка экспериментов",
                    "Оно написано слишком разговорным языком",
                    "В нём не хватает ссылок на историю графовых нейросетей",
                    "Оно слишком долго подводит к сути и поздно называет решаемую проблему"
                ],
                "correct_idx": 3,
                "explanation_ru": "Профессор замечает: «your introduction takes nearly two columns before stating what problem you're actually solving»."
            },
            {
                "question": "Какое противоречие в тексте Дэниела сразу заметят рецензенты, по мнению профессора?",
                "options": [
                    "Аннотация заявляет о превосходстве над всеми подходами, хотя на плотных графах метод уступает трансформерному бейзлайну",
                    "В разделе Discussion отсутствуют графики",
                    "Разные единицы измерения в таблицах 1 и 2",
                    "Список литературы оформлен в неверном стиле"
                ],
                "correct_idx": 0,
                "explanation_ru": "Профессор указывает: «you write 'our method outperforms all previous approaches' in the abstract, yet in Table 2 it trails the transformer baseline on dense graphs»."
            },
            {
                "question": "Почему профессор Шоу советует честно описывать ограничения (boundary conditions) метода?",
                "options": [
                    "Это позволяет не сравнивать метод с сильными бейзлайнами",
                    "Это демонстрирует научную зрелость и заранее нейтрализует часть критики рецензентов",
                    "Это обязательное условие, чтобы увеличить объём статьи до восьми страниц",
                    "Рецензенты обычно не читают подраздел Limitations"
                ],
                "correct_idx": 1,
                "explanation_ru": "Она подчёркивает: «Candidly discussing boundary conditions doesn't weaken a paper—it signals scientific maturity and pre-empts half the reviewer critiques»."
            }
        ]
    },
    "en_c2_ellipsis_fronting": {
        "title": "The Economics of Attention in an Always-On Culture",
        "format": "📻 Интервью",
        "cefr": "C2",
        "context_ru": "Ведущая культурного обозрения Беатрис беседует с эссеистом и исследователем медиа Малкольмом о фрагментации внимания в цифровую эпоху.",
        "speakers": [
            {
                "id": "A",
                "name": "Beatrice",
                "role": "Cultural radio host (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Malcolm",
                "role": "Media scholar & essayist (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Malcolm, your latest collection of essays opens with a striking claim: information we have in abundance; silence we have turned into a luxury good. Did you always view digital overload in economic terms?",
                "ru": "Малкольм, ваш новый сборник эссе открывается ярким тезисом: информации у нас в избытке, а тишину мы превратили в предмет роскоши. Вы всегда рассматривали цифровую перегрузку в экономических категориях?"
            },
            {
                "speaker": "B",
                "text": "Not initially, no. Like most academics, I started out blaming individual lack of discipline—as though willpower alone could outmatch billion-dollar recommendation engines. It can't, and pretending it can only breeds guilt.",
                "ru": "Поначалу нет. Как и большинство учёных, я сперва винил недостаток личной дисциплины — словно одна лишь сила воли способна переиграть рекомендательные движки с миллиардными бюджетами. Не способна, а притворство, будто может, лишь порождает чувство вины."
            },
            {
                "speaker": "A",
                "text": "Interesting. Yet critics argue people genuinely enjoy quick feeds—and that every new medium, from the paperback novel to television, triggered the exact same moral panic.",
                "ru": "Интересно. И всё же критики возражают, что людям искренне нравятся быстрые ленты — и что каждое новое медиа, от карманных романов до телевидения, вызывало точно такую же моральную панику."
            },
            {
                "speaker": "B",
                "text": "True enough, up to a point. Persuasive though that historical parallel sounds, a paperback never dynamically rewrote its next paragraph to keep your eyes glued to the page, nor did it ping your pocket at midnight.",
                "ru": "Верно, до известного предела. Как бы убедительно ни звучала эта историческая параллель, книга в мягкой обложке никогда не переписывала динамически следующий абзац, чтобы удержать ваш взгляд на странице, и не вибрировала в кармане в полночь."
            },
            {
                "speaker": "A",
                "text": "So it's the adaptive feedback loop—not speed itself—that worries you?",
                "ru": "То есть вас беспокоит именно адаптивная петля обратной связи, а не сама скорость?"
            },
            {
                "speaker": "B",
                "text": "Precisely. Speed I can live with; relentless behavioral optimization I find far more corrosive. Deep thought requires stretches of boredom, and boredom is precisely what modern interfaces are engineered to eradicate.",
                "ru": "Именно. Со скоростью я ещё могу мириться; куда более разрушительной я считаю неустанную поведенческую оптимизацию. Глубокое мышление требует промежутков скуки, а скука — именно то, что современные интерфейсы спроектированы искоренять."
            },
            {
                "speaker": "A",
                "text": "If individual self-restraint falls short, what would a structural remedy look like?",
                "ru": "Если личного самоограничения недостаточно, как выглядело бы структурное решение?"
            },
            {
                "speaker": "B",
                "text": "Three modest shifts: chronological feeds by default, friction before infinite autoplay, and civic spaces—libraries, commuter trains, classrooms—where going offline is the norm rather than an eccentricity.",
                "ru": "Три скромных сдвига: хронологические ленты по умолчанию, лёгкий барьер перед бесконечным автовоспроизведением и общественные пространства — библиотеки, пригородные поезда, аудитории — где быть офлайн считается нормой, а не чудачеством."
            }
        ],
        "questions": [
            {
                "question": "Как изменился взгляд Малкольма на причины цифровой перегрузки со временем?",
                "options": [
                    "Он считает, что проблема касается исключительно телевидения",
                    "Он перестал считать проблемой рекомендации и теперь винит только личную дисциплину",
                    "Раньше он винил нехватку самодисциплины, но теперь считает, что одна сила воли не способна противостоять алгоритмам",
                    "Он пришёл к выводу, что никакой перегрузки на самом деле нет"
                ],
                "correct_idx": 2,
                "explanation_ru": "Малкольм признаёт перемену позиции: «I started out blaming individual lack of discipline—as though willpower alone could outmatch billion-dollar recommendation engines. It can't»."
            },
            {
                "question": "Как Малкольм опровергает параллель между современными лентами и печатными книгами?",
                "options": [
                    "Раньше люди читали книги быстрее, чем сейчас",
                    "Книги не переписывают содержание в реальном времени ради удержания внимания и не шлют уведомления ночью",
                    "Книги стоили значительно дороже подписок",
                    "Книги никогда не вызывали общественных споров"
                ],
                "correct_idx": 1,
                "explanation_ru": "Он возражает: «a paperback never dynamically rewrote its next paragraph to keep your eyes glued to the page, nor did it ping your pocket at midnight»."
            },
            {
                "question": "Какую роль, по мнению Малкольма, играет скука для глубокого мышления?",
                "options": [
                    "Он считает скуку исключительно экономическим термином",
                    "Промежутки скуки необходимы для глубокого мышления, но интерфейсы стремятся их уничтожить",
                    "Скука мешает творчеству и должна устраняться интерфейсами",
                    "Скука возникает только при чтении хронологических лент"
                ],
                "correct_idx": 1,
                "explanation_ru": "Малкольм подчёркивает: «Deep thought requires stretches of boredom, and boredom is precisely what modern interfaces are engineered to eradicate»."
            }
        ]
    },
    "en_c2_inversion_participles": {
        "title": "Reproducibility vs. Speed in Modern Scientific Publishing",
        "format": "🎓 Семинар",
        "cefr": "C2",
        "context_ru": "На межкафедральном коллоквиуме доктор Харриет Вэнс и редактор научного журнала Джонатан спорят о балансе между скоростью препринтов и строгостью рецензирования.",
        "speakers": [
            {
                "id": "A",
                "name": "Dr. Harriet Vance",
                "role": "Computational Biologist (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Jonathan",
                "role": "Journal Senior Editor (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Jonathan, having watched preprints accelerate vaccine research during the pandemic, many young investigators now regard traditional eighteen-month peer review as an anachronism. Surely speed has proven its worth?",
                "ru": "Джонатан, наблюдая, как препринты ускорили исследования вакцин во время пандемии, многие молодые учёные теперь считают традиционное восемнадцатимесячное рецензирование анахронизмом. Разве скорость не доказала свою ценность?"
            },
            {
                "speaker": "B",
                "text": "Indisputably, rapid dissemination saved lives in an emergency. Yet seldom have we seen unvetted claims travel so effortlessly from a preprint server into front-page headlines—and rarely do retractions receive a fraction of the same publicity.",
                "ru": "Бесспорно, быстрое распространение спасло жизни в чрезвычайной ситуации. Однако редко мы видели, чтобы непроверенные заявления с такой лёгкостью перекочёвывали с сервера препринтов на первые полосы газет — и редко опровержения получают хотя бы долю той же огласки."
            },
            {
                "speaker": "A",
                "text": "Granted, media sensationalism is a hazard. That said, constrained as journals are by unpaid volunteers, conventional peer review catches surprisingly few statistical or coding errors anyway.",
                "ru": "Согласна, сенсационность СМИ — реальная опасность. И тем не менее, стеснённые зависимостью от неоплачиваемых волонтёров, классические журналы всё равно вылавливают на удивление мало статистических и программных ошибок."
            },
            {
                "speaker": "B",
                "text": "Touché. Driven by publish-or-perish incentives, both authors and reviewers are stretched impossibly thin. Were funding agencies to reward replication studies and clean code artefacts alongside novel breakthroughs, the entire ecosystem would steady itself.",
                "ru": "В точку. Подгоняемые системой «публикуйся или исчезни», и авторы, и рецензенты работают на пределе. Если бы грантовые фонды поощряли исследования воспроизводимости и качественный код наравне с громкими прорывами, вся экосистема стабилизировалась бы."
            },
            {
                "speaker": "A",
                "text": "Couldn't agree more! Registered reports—where a study's methodology is vetted before a single data point is collected—strike me as one of the cleanest reforms on the table.",
                "ru": "Полностью согласна! Зарегистрированные отчёты — когда методология проверяется ещё до сбора первого наблюдения — кажутся мне одной из самых чистых реформ на повестке."
            },
            {
                "speaker": "B",
                "text": "Indeed. Stripped of the pressure to produce flashy positive outcomes, researchers become far less tempted to massage p-values after the fact.",
                "ru": "Действительно. Освобождённые от давления выдать эффектный положительный результат, исследователи гораздо меньше поддаются искушению подгонять p-value постфактум."
            },
            {
                "speaker": "A",
                "text": "Not until tenure committees stop counting impact factors like baseball cards, though, will early-career scientists feel safe embracing slower, more rigorous formats.",
                "ru": "Однако до тех пор, пока комиссии по постоянным должностям не перестанут подсчитывать импакт-факторы как бейсбольные карточки, молодые учёные не почувствуют себя в безопасности, выбирая более медленные и строгие форматы."
            },
            {
                "speaker": "B",
                "text": "Sadly true. Culture shifts only when promotion criteria do—everything else is window dressing.",
                "ru": "Увы, это правда. Культура меняется только тогда, когда меняются критерии карьерного роста — всё остальное лишь косметика."
            }
        ],
        "questions": [
            {
                "question": "В чём Джонатан видит главную опасность широкого использования препринтов?",
                "options": [
                    "Непроверенные заявления легко попадают в заголовки СМИ, тогда как опровержения получают гораздо меньше внимания",
                    "Препринты слишком дорого обходятся университетам",
                    "Молодые учёные отказываются публиковать препринты",
                    "Препринты замедлили разработку вакцин"
                ],
                "correct_idx": 0,
                "explanation_ru": "Джонатан использует инверсию: «seldom have we seen unvetted claims travel so effortlessly from a preprint server into front-page headlines—and rarely do retractions receive a fraction of the same publicity»."
            },
            {
                "question": "Как формат зарегистрированных отчётов (registered reports) помогает бороться с искажением результатов?",
                "options": [
                    "Методология одобряется до сбора данных, что снижает давление «подогнать» положительный результат постфактум",
                    "Статьи публикуются без какой-либо проверки экспертами",
                    "Журналы оплачивают рецензентам работу только за положительные выводы",
                    "Авторы скрывают свою методологию до конца эксперимента"
                ],
                "correct_idx": 0,
                "explanation_ru": "Харриет описывает суть («methodology is vetted before a single data point is collected»), а Джонатан добавляет: «researchers become far less tempted to massage p-values after the fact»."
            },
            {
                "question": "Без какого условия, по мнению обоих собеседников, реформы научной культуры останутся лишь «косметикой»?",
                "options": [
                    "Без полного запрета серверов препринтов",
                    "Без увеличения срока рецензирования до двух лет",
                    "Без изменения критериев карьерного продвижения и отказа от механического подсчёта импакт-факторов",
                    "Без сокращения числа аспирантов"
                ],
                "correct_idx": 2,
                "explanation_ru": "Харриет говорит: «Not until tenure committees stop counting impact factors like baseball cards...», и Джонатан подтверждает: «Culture shifts only when promotion criteria do—everything else is window dressing»."
            }
        ]
    },
    "en_c2_nuance_modality": {
        "title": "Liability and Regulation for Autonomous Vehicles",
        "format": "📻 Интервью",
        "cefr": "C2",
        "context_ru": "В передаче о технологическом праве Филиппа и юрист Грегори обсуждают, кто должен нести ответственность за ошибки беспилотных автомобилей.",
        "speakers": [
            {
                "id": "A",
                "name": "Philippa",
                "role": "Legal affairs broadcaster (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Gregory",
                "role": "Technology law professor (CA)",
                "accent": "en-CA",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Gregory, a driverless shuttle clipped a cyclist in a pilot zone last week—nobody was seriously hurt, thankfully, yet the legal ambiguity has set off alarm bells. Surely the software maker ought to bear full liability?",
                "ru": "Грегори, на прошлой неделе беспилотный шаттл задел велосипедиста в пилотной зоне — к счастью, никто серьёзно не пострадал, но правовая неопределённость вызвала тревогу. Разве разработчик софта не должен нести полную ответственность?"
            },
            {
                "speaker": "B",
                "text": "One might be forgiven for thinking it's that straightforward, Philippa. In practice, modern vehicles combine a hardware manufacturer, a lidar vendor, a fleet operator, and a constantly updated perception stack—any one of which could conceivably have contributed to the lapse.",
                "ru": "Можно понять, почему это кажется столь простым, Филиппа. На практике современные машины объединяют производителя железа, поставщика лидаров, оператора автопарка и постоянно обновляемый стек восприятия — и любой из них потенциально мог способствовать сбою."
            },
            {
                "speaker": "A",
                "text": "Wait—so if a human 'safety passenger' is sitting behind the wheel in a Level 3 car, might courts still hold them negligent for failing to intervene in two seconds?",
                "ru": "Постойте — если за рулём автомобиля третьего уровня автономности сидит «страхующий пассажир», могут ли суды всё равно признать его виновным в халатности за то, что он не успел перехватить управление за две секунды?"
            },
            {
                "speaker": "B",
                "text": "They shouldn't, in my view, though outdated statutes might well tempt insurers to argue precisely that. Human-factors research suggests a disengaged driver can scarcely be expected to regain situational awareness in under five seconds.",
                "ru": "На мой взгляд, не должны, хотя устаревшие законы вполне могут подтолкнуть страховщиков именно к такому аргументу. Исследования человеческого фактора показывают, что от отвлечённого водителя едва ли можно ожидать восстановления понимания обстановки менее чем за пять секунд."
            },
            {
                "speaker": "A",
                "text": "That's a chilling grey zone. Could no-fault enterprise insurance—similar to how aviation handles passenger claims—cut through years of finger-pointing?",
                "ru": "Жуткая серая зона. Могло бы корпоративное страхование без установления вины — по аналогии с тем, как авиация обрабатывает претензии пассажиров — положить конец годам перекладывания ответственности?"
            },
            {
                "speaker": "B",
                "text": "It would certainly compensate victims swiftly, while allowing insurers to recover costs behind the scenes once black-box telemetry is audited. Still, mandatory transparency must accompany any such regime.",
                "ru": "Оно определённо обеспечило бы быструю компенсацию пострадавшим, позволяя страховщикам взыскивать расходы в рабочем порядке после аудита телеметрии «чёрного ящика». Тем не менее любой подобный режим должен сопровождаться обязательной прозрачностью."
            },
            {
                "speaker": "A",
                "text": "Meaning companies shouldn't be allowed to hide near-miss data behind trade-secret claims?",
                "ru": "То есть компаниям не должно быть позволено прятать данные о предаварийных ситуациях за коммерческой тайной?"
            },
            {
                "speaker": "B",
                "text": "Exactly. Were regulators to settle for self-reported safety milestones alone, public confidence would remain brittle—and rightly so.",
                "ru": "Именно. Если бы регуляторы довольствовались исключительно отчётами самих компаний о безопасности, общественное доверие оставалось бы хрупким — и вполне справедливо."
            }
        ],
        "questions": [
            {
                "question": "Почему Грегори считает вопрос ответственности за инцидент с беспилотником сложнее, чем просто «виноват разработчик софта»?",
                "options": [
                    "Никто не ведёт запись телеметрии в беспилотных автомобилях",
                    "Велосипедисты всегда нарушают правила в пилотных зонах",
                    "В работе машины задействованы производитель железа, поставщик лидаров, оператор парка и обновляемый софт",
                    "Суды не имеют права рассматривать дела с участием шаттлов"
                ],
                "correct_idx": 2,
                "explanation_ru": "Грегори перечисляет цепочку участников: «a hardware manufacturer, a lidar vendor, a fleet operator, and a constantly updated perception stack—any one of which could conceivably have contributed»."
            },
            {
                "question": "Что исследования человеческого фактора говорят о «страхующем водителе» в машине третьего уровня автономности?",
                "options": [
                    "Он способен мгновенно перехватить управление за одну секунду",
                    "Он несёт полную уголовную ответственность при любых условиях",
                    "Он вообще не должен сидеть в автомобиле",
                    "От него едва ли можно ожидать возвращения контроля над ситуацией быстрее чем за пять секунд"
                ],
                "correct_idx": 3,
                "explanation_ru": "Грегори ссылается на данные: «a disengaged driver can scarcely be expected to regain situational awareness in under five seconds»."
            },
            {
                "question": "Какое обязательное условие Грегори выдвигает наряду с системой быстрого страхового возмещения?",
                "options": [
                    "Повышение тарифов для велосипедистов",
                    "Полный запрет пилотных зон в городах",
                    "Обязательная прозрачность данных о предаварийных инцидентах без прикрытия коммерческой тайной",
                    "Опора исключительно на добровольные отчёты самих компаний"
                ],
                "correct_idx": 2,
                "explanation_ru": "Грегори настаивает на «mandatory transparency» и соглашается с Филиппой, что компании не должны скрывать «near-miss data behind trade-secret claims»."
            }
        ]
    },
    "en_c2_idioms_rhetoric": {
        "title": "Independent Thinking in an Age of Instant Summaries",
        "format": "📻 Интервью",
        "cefr": "C2",
        "context_ru": "В подкасте об идеях Камилла и философ науки Артур обсуждают, как мгновенные ИИ-резюме влияют на способность к самостоятельному суждению.",
        "speakers": [
            {
                "id": "A",
                "name": "Camille",
                "role": "Ideas podcast host (UK)",
                "accent": "en-GB",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Arthur",
                "role": "Philosopher & author (US)",
                "accent": "en-US",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Arthur, you recently caused quite a stir by calling one-click document summaries 'cognitive junk food'. Aren't you throwing the baby out with the bathwater? Surely busy professionals need ways to triage a hundred-page report?",
                "ru": "Артур, вы недавно вызвали настоящий переполох, назвав резюме документов в один клик «когнитивным фастфудом». Разве вы не выплёскиваете с водой и ребёнка? Неужели занятым профессионалам не нужны способы быстро разбирать стостраничные отчёты?"
            },
            {
                "speaker": "B",
                "text": "Fair challenge, Camille—let me draw a sharper line. For pure triage, deciding whether a dense filing merits your afternoon, a summary is a godsend. The danger sets in when we mistake the map for the territory and stop reading primary sources altogether.",
                "ru": "Справедливый вызов, Камилла — позвольте провести более чёткую грань. Для первичной сортировки, чтобы решить, заслуживает ли объёмный документ вашего времени, резюме — просто находка. Опасность начинается там, где мы принимаем карту за территорию и вовсе перестаём читать первоисточники."
            },
            {
                "speaker": "A",
                "text": "Wait—what actually gets lost when you consume the bullet-point takeaway instead of wrestling with the full argument?",
                "ru": "Постойте — а что именно теряется, когда человек потребляет сухие тезисы вместо того, чтобы продираться через всю аргументацию целиком?"
            },
            {
                "speaker": "B",
                "text": "Everything that resists neat compression! The tentative caveats, the quiet contradictions in footnote twelve, the friction of sitting with an idea you half disagree with. Smooth summaries iron out the very wrinkles where original insight begins.",
                "ru": "Всё, что сопротивляется аккуратному сжатию! Осторожные оговорки, тихие противоречия в двенадцатой сноске, трение от столкновения с мыслью, с которой вы наполовину не согласны. Гладкие пересказы разглаживают именно те складки, с которых начинается собственное прозрение."
            },
            {
                "speaker": "A",
                "text": "That's a vivid metaphor. Still, didn't Socrates worry that writing itself would atrophy human memory? Might we simply be shifting our intellectual energy upward?",
                "ru": "Яркая метафора. И всё же разве Сократ не переживал, что сама письменность атрофирует человеческую память? Возможно, мы просто переносим интеллектуальную энергию на более высокий уровень?"
            },
            {
                "speaker": "B",
                "text": "We might—if we use the saved hours to synthesize, question, and build harder arguments. But if we outsource the first draft of our thinking and then rubber-stamp the output, we don't elevate judgement; we quietly surrender it.",
                "ru": "Могли бы — если тратим сэкономленные часы на синтез, постановку вопросов и построение более глубоких аргументов. Но если мы отдаём на аутсорс сам первый черновик своей мысли, а затем бездумно штампуем результат, мы не возвышаем суждение — мы тихо сдаём его."
            },
            {
                "speaker": "A",
                "text": "So how do you keep your own critical muscles sharp in practice?",
                "ru": "Как же вы на практике держите собственные «критические мышцы» в тонусе?"
            },
            {
                "speaker": "B",
                "text": "Simple rule of thumb: on anything that truly matters to my work, I write my own messy half-page reaction before consulting any tool or commentary. Once you've committed a thought to paper, you can engage a machine as a sparring partner rather than an oracle.",
                "ru": "Простое практическое правило: по любому вопросу, который действительно важен для моей работы, я пишу собственный сбивчивый полустраничный отклик до того, как обращаться к любым инструментам или комментариям. Как только вы зафиксировали свою мысль на бумаге, с машиной можно работать как со спарринг-партнёром, а не как с оракулом."
            }
        ],
        "questions": [
            {
                "question": "В каком случае Артур всё-таки признаёт ИИ-резюме полезным инструментом?",
                "options": [
                    "Для полной замены чтения научных первоисточников",
                    "Для написания финальной версии эссе без правок",
                    "Он категорически отвергает резюме в любых ситуациях",
                    "Для первичной сортировки (triage), чтобы решить, стоит ли углубляться в объёмный документ"
                ],
                "correct_idx": 3,
                "explanation_ru": "Артур уточняет позицию: «For pure triage, deciding whether a dense filing merits your afternoon, a summary is a godsend»."
            },
            {
                "question": "Что, по мнению Артура, «разглаживают» и уничтожают чересчур гладкие резюме?",
                "options": [
                    "Оговорки, скрытые противоречия и интеллектуальное сопротивление текста, из которого рождается собственное понимание",
                    "Скорость чтения занятых специалистов",
                    "Грамматические ошибки авторов",
                    "Только библиографические ссылки в конце книги"
                ],
                "correct_idx": 0,
                "explanation_ru": "Он перечисляет: «The tentative caveats, the quiet contradictions in footnote twelve, the friction of sitting with an idea... Smooth summaries iron out the very wrinkles where original insight begins»."
            },
            {
                "question": "Каким практическим правилом пользуется Артур, чтобы сохранить самостоятельность мышления?",
                "options": [
                    "Он вообще не пользуется цифровыми инструментами в работе",
                    "Он просит ИИ сначала написать критику, а потом просто подписывает её",
                    "Он читает только античную философию в бумажном виде",
                    "Он сначала сам записывает черновой отклик на полстраницы, и лишь потом использует инструменты как спарринг-партнёра"
                ],
                "correct_idx": 3,
                "explanation_ru": "Артур делится правилом: «I write my own messy half-page reaction before consulting any tool... you can engage a machine as a sparring partner rather than an oracle»."
            }
        ]
    },
    "de_a1_start": {
        "title": "Erster Kaffee auf dem Campus in Linz",
        "format": "🎙 Диалог",
        "cefr": "A1",
        "context_ru": "Двое студентов знакомятся в очереди в университетском кафе в Линце перед утренней лекцией.",
        "speakers": [
            {
                "id": "A",
                "name": "Anna",
                "role": "Studentin aus München (DE)",
                "accent": "de-DE",
                "gender": "female"
            },
            {
                "id": "B",
                "name": "Lukas",
                "role": "Student aus Linz (AT)",
                "accent": "de-AT",
                "gender": "male"
            }
        ],
        "turns": [
            {
                "speaker": "A",
                "text": "Hallo! Ist dieser Platz hier noch frei?",
                "ru": "Привет! Это место здесь ещё свободно?"
            },
            {
                "speaker": "B",
                "text": "Servus! Ja, klar, setz dich gerne. Ich bin Lukas. Bist du neu hier an der JKU?",
                "ru": "Привет! Да, конечно, садись. Я Лукас. Ты новенькая здесь, в JKU?"
            },
            {
                "speaker": "A",
                "text": "Danke! Ich heiße Anna. Ja, heute ist mein erster Tag. Ich komme aus München und studiere jetzt Künstliche Intelligenz.",
                "ru": "Спасибо! Меня зовут Анна. Да, сегодня мой первый день. Я из Мюнхена и теперь изучаю искусственный интеллект."
            },
            {
                "speaker": "B",
                "text": "Super, willkommen in Linz! Ich studiere auch Informatik im dritten Semester. Was möchtest du trinken?",
                "ru": "Супер, добро пожаловать в Линц! Я тоже учусь на информатике, на третьем семестре. Что ты будешь пить?"
            },
            {
                "speaker": "A",
                "text": "Ich nehme einen Kaffee mit Milch und vielleicht ein Croissant. Und du?",
                "ru": "Я возьму кофе с молоком и, пожалуй, круассан. А ты?"
            },
            {
                "speaker": "B",
                "text": "Ich trinke heute nur einen grünen Tee. Um neun Uhr habe ich schon meine Mathe-Vorlesung im Hörsaal eins.",
                "ru": "Я сегодня пью только зелёный чай. В девять часов у меня уже лекция по математике в первой аудитории."
            },
            {
                "speaker": "A",
                "text": "Oh, wirklich? Meine Vorlesung ist auch im Hörsaal eins! Wo ist das Gebäude genau?",
                "ru": "О, правда? Моя лекция тоже в первой аудитории! Где именно находится это здание?"
            },
            {
                "speaker": "B",
                "text": "Kein Problem, es ist ganz in der Nähe vom Teich. Wir können in zehn Minuten zusammen hingehen!",
                "ru": "Без проблем, оно совсем рядом с прудом. Мы можем пойти туда вместе через десять минут!"
            }
        ],
        "questions": [
            {
                "question": "Откуда приехала Анна и какую специальность она изучает?",
                "options": [
                    "Из Вены, изучает экономику",
                    "Из Линца, изучает медицину",
                    "Из Мюнхена, изучает искусственный интеллект",
                    "Из Берлина, изучает информатику на третьем семестре"
                ],
                "correct_idx": 2,
                "explanation_ru": "Анна представляется: «Ich komme aus München und studiere jetzt Künstliche Intelligenz»."
            },
            {
                "question": "Что Лукас решил выпить в кафе?",
                "options": [
                    "Апельсиновый сок и бутерброд",
                    "Только зелёный чай",
                    "Только чёрный кофе",
                    "Кофе с молоком и круассан"
                ],
                "correct_idx": 1,
                "explanation_ru": "Лукас отвечает: «Ich trinke heute nur einen grünen Tee»."
            },
            {
                "question": "Почему Лукас предлагает Анне пойти вместе через десять минут?",
                "options": [
                    "Они оба живут в одном общежитии",
                    "Он хочет показать ей библиотеку вместо лекции",
                    "У обоих лекция в девять часов в первой аудитории, и Лукас знает дорогу",
                    "Кафе закрывается через десять минут"
                ],
                "correct_idx": 2,
                "explanation_ru": "Выясняется, что у обоих пара в «Hörsaal eins», и Лукас предлагает: «Wir können in zehn Minuten zusammen hingehen!»."
            }
        ]
    }
}
