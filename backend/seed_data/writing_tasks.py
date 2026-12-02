"""
Progressive B2 -> C1 -> Bachelor Thesis Academic Writing Curriculum.
Designed to gradually build skills over 1.5-2 years toward writing an AI Bachelor's Thesis at JKU Linz:
  Stage 1 (B2,  80-130 words):  Structured Academic Paragraph (PEEL)
  Stage 2 (B2+, 130-190 words): Argumentation & Compare/Contrast
  Stage 3 (B2-C1, 160-230 words): Research Abstract & Problem Statement
  Stage 4 (C1,  220-320 words): Methodology, Results & Limitations
  Stage 5 (C1+, 320-500 words): Mini Research Essay / Thesis Section Capstone
  + Free/Custom Thesis Draft mode & German (DE) starter task.
"""

ACADEMIC_PHRASEBANK = {
    "en": [
        {
            "group": "Введение и проблема (Introduction & Gap)",
            "phrases": [
                "In recent years, ... has attracted considerable attention.",
                "Despite significant progress in ..., several challenges remain.",
                "Little attention has been paid to ...",
                "The primary objective of this study is to investigate ...",
            ],
        },
        {
            "group": "Связки и контраст (Cohesion & Contrast)",
            "phrases": [
                "Furthermore, ...",
                "Consequently, ...",
                "Whereas ... focuses on X, ... addresses Y.",
                "Nevertheless, this approach suffers from ...",
                "Albeit computationally efficient, the method ...",
                "In terms of generalization, ...",
            ],
        },
        {
            "group": "Академическая осторожность (Hedging)",
            "phrases": [
                "These findings suggest that ...",
                "This phenomenon appears to stem from ...",
                "It can be argued that ...",
                "Under certain assumptions, the model tends to ...",
            ],
        },
        {
            "group": "Методология и результаты (Methods & Results)",
            "phrases": [
                "To ensure reproducibility, we fixed ...",
                "Our proposed method outperforms the baseline by ...",
                "Empirical results demonstrate a statistically significant improvement.",
                "A key limitation of this experiment is that ...",
            ],
        },
        {
            "group": "Вывод (Conclusion & Future Work)",
            "phrases": [
                "Taken together, these results indicate that ...",
                "Future work should explore ...",
                "In conclusion, while ... remains challenging, ...",
            ],
        },
    ],
    "de": [
        {
            "group": "Введение и структура (Einleitung)",
            "phrases": [
                "In den letzten Jahren hat ... zunehmend an Bedeutung gewonnen.",
                "Ziel dieses Abschnitts ist es, ... zu untersuchen.",
                "Darüber hinaus zeigt sich, dass ...",
                "Im Gegensatz dazu ...",
                "Zusammenfassend lässt sich festhalten, dass ...",
            ],
        }
    ],
}

WRITING_TASKS = [
    # ---- Stage 1: Single Cohesive Academic Paragraph (B2) ----
    {
        "id": "en_w_stage1_peel",
        "language_code": "en",
        "stage": 1,
        "stage_label": "Этап 1 • Академический абзац (PEEL)",
        "level": "B2",
        "min_words": 80,
        "max_words": 130,
        "title": "Why Regularization Matters in Machine Learning",
        "subtitle": "Учимся писать один плотный, логичный абзац без «воды» по формуле Point → Evidence → Explanation → Link",
        "prompt_ru": "Напишите один связный академический абзац (80–130 слов) о том, почему регуляризация (например, L2 или dropout) важна при обучении нейронных сетей на небольших датасетах. Избегайте разговорных сокращений (don't, isn't).",
        "checklist": [
            "Начните с чёткого главного тезиса (Topic Sentence)",
            "Приведите конкретный механизм (overfitting, generalization, weight decay / dropout)",
            "Используйте минимум 2 связки (e.g., consequently, whereas, therefore, furthermore)",
            "Избегайте разговорных сокращений (пишите do not вместо don't)",
        ],
        "target_connectors": ["consequently", "therefore", "furthermore", "however", "whereas", "moreover", "thus"],
        "sample_outline": "1) Topic sentence: Overfitting poses a major challenge when training neural networks on limited data.\n2) Explanation: Without constraints, models memorize noise rather than underlying patterns.\n3) Evidence/Example: Techniques such as L2 regularization and dropout penalize excessive complexity.\n4) Link: Consequently, regularization substantially improves generalization to unseen data.",
    },
    # ---- Stage 2: Compare & Contrast / Argumentation (B2+) ----
    {
        "id": "en_w_stage2_compare",
        "language_code": "en",
        "stage": 2,
        "stage_label": "Этап 2 • Сравнение и аргументация",
        "level": "B2+",
        "min_words": 130,
        "max_words": 190,
        "title": "Interpretability vs. Accuracy: Linear Models vs. Deep Neural Networks",
        "subtitle": "Два связанных абзаца: сопоставление подходов, контрастные связки и академический hedging",
        "prompt_ru": "Напишите мини-эссе из 2–3 абзацев (130–190 слов), сравнивая интерпретируемые модели (например, линейную регрессию или деревья решений) с глубокими нейросетями. Когда стоит выбрать один подход вместо другого?",
        "checklist": [
            "Разбейте текст на 2–3 логических абзаца",
            "Используйте контрастные связки (whereas, nevertheless, on the other hand, albeit)",
            "Примените академическую осторожность / hedging (tends to, suggests, may, often)",
            "Добавьте хотя бы одно условное предложение (Conditional) или инверсию",
        ],
        "target_connectors": ["whereas", "nevertheless", "however", "albeit", "on the other hand", "in terms of", "provided that"],
        "sample_outline": "Paragraph 1: Trade-off between transparency and predictive capacity.\nParagraph 2: Strengths of linear models (healthcare/finance) vs deep networks (vision/NLP).\nParagraph 3: Conclusion — model selection depends on domain risk and data scale.",
    },
    # ---- Stage 3: Research Paper Abstract & Problem Statement (B2–C1) ----
    {
        "id": "en_w_stage3_abstract",
        "language_code": "en",
        "stage": 3,
        "stage_label": "Этап 3 • Abstract научной работы",
        "level": "B2–C1",
        "min_words": 160,
        "max_words": 230,
        "title": "Writing a Research Abstract (Context → Gap → Method → Results)",
        "subtitle": "Главный навык для бакалаврской работы: сжатый научный Abstract по стандарту конференций (NeurIPS/ICML)",
        "prompt_ru": "Напишите полноценный научный Abstract (160–230 слов) для вымышленного или реального учебного исследования по AI (например, «Эффективное дообучение небольших языковых моделей для образовательных задач» или «Снижение смещения в классификаторах изображений»). Выдержите 5 шагов: контекст → пробел в исследованиях → предложенный метод → экспериментальные результаты → вывод.",
        "checklist": [
            "Контекст (1–2 предложения): почему тема важна сейчас",
            "Пробел / проблема (However / Despite recent advances...)",
            "Ваш метод (In this work, we propose / evaluate...)",
            "Результаты и метрики (outperforms the baseline, empirical results demonstrate...)",
            "Краткий итог и значение работы (Our findings suggest...)",
        ],
        "target_connectors": ["despite", "however", "furthermore", "consequently", "nevertheless", "specifically"],
        "sample_outline": "1. Context: Large language models excel at reasoning but require substantial compute.\n2. Gap: However, deploying them on consumer hardware remains challenging.\n3. Method: We propose a lightweight distillation pipeline...\n4. Results: Across three benchmarks, our model achieves 94% of teacher accuracy...\n5. Conclusion: These findings indicate that compact models...",
    },
    # ---- Stage 4: Methodology, Experimental Setup & Limitations (C1) ----
    {
        "id": "en_w_stage4_methods",
        "language_code": "en",
        "stage": 4,
        "stage_label": "Этап 4 • Методология и ограничения",
        "level": "C1",
        "min_words": 220,
        "max_words": 320,
        "title": "Experimental Setup, Evaluation & Limitations Section",
        "subtitle": "Как описывать эксперименты, воспроизводимость и честно разбирать ограничения (Threats to Validity)",
        "prompt_ru": "Напишите раздел «Methodology & Limitations» (220–320 слов) для исследовательского проекта по машинному обучению или алгоритмам. Опишите: 1) выбор датасета и разбиение (train/val/test, защита от data leakage), 2) базовую модель (baseline) и метрики оценки, 3) меры для воспроизводимости (random seed, confidence intervals), 4) минимум два честных ограничения вашего эксперимента.",
        "checklist": [
            "Минимум 3 структурированных абзаца (Setup / Evaluation / Limitations)",
            "Использованы точные термины (baseline, reproducibility, variance / confidence interval, data leakage)",
            "Уместный пассивный залог там, где важен процесс (models were evaluated, hyperparameters were tuned)",
            "Честная, но конструктивная формулировка ограничений (A key limitation..., Future work should...)",
        ],
        "target_connectors": ["furthermore", "consequently", "nevertheless", "whereas", "specifically", "in addition", "although"],
        "sample_outline": "Paragraph 1 (Data & Preprocessing): Dataset description, stratified split, avoiding data leakage.\nParagraph 2 (Training & Metrics): Baseline comparison, hyperparameter search, fixed random seeds across 5 runs.\nParagraph 3 (Limitations): Small domain scope, compute constraints, and concrete direction for future work.",
    },
    # ---- Stage 5: Mini Research Essay / Bachelor Thesis Capstone (C1+) ----
    {
        "id": "en_w_stage5_capstone",
        "language_code": "en",
        "stage": 5,
        "stage_label": "Этап 5 • Мини-исследование (Бакалаврская C1+)",
        "level": "C1+",
        "min_words": 320,
        "max_words": 500,
        "title": "Bachelor Thesis Practice: Should AI Systems Be Regulated Differently in Research vs. Industry?",
        "subtitle": "Полноценное связное академическое эссе на 4–5 абзацев с синтезом аргументов, контраргументами и выводом",
        "prompt_ru": "Напишите развёрнутое академическое эссе (320–500 слов) из 4–5 абзацев. Раскройте: 1) введение и тезис, 2) аргументы за свободу открытых академических исследований, 3) контраргументы (безопасность, неправомерное использование, предвзятость данных), 4) синтез и ваше взвешенное предложение, 5) заключение с перспективой на будущее.",
        "checklist": [
            "4–5 чётко разделённых абзацев с плавными переходами между ними",
            "Богатый академический стиль (без разговорных клише и сокращений)",
            "Минимум 5 разнообразных связок (nevertheless, whereas, albeit, consequently, provided that, furthermore)",
            "Использована хотя бы одна продвинутая конструкция (Inversion или Mixed/3rd Conditional)",
            "Сбалансированная позиция с академическим hedging и сильным заключением",
        ],
        "target_connectors": ["nevertheless", "whereas", "consequently", "furthermore", "albeit", "despite", "provided that", "therefore"],
        "sample_outline": "1. Introduction: Rise of foundation models + clear thesis statement.\n2. Academic Openness: Reproducibility, peer review, innovation.\n3. Risks & Counterarguments: Misuse, opacity, safety benchmarks.\n4. Proposed Synthesis: Tiered regulation distinguishing open research from high-risk deployment.\n5. Conclusion: Restate thesis + outlook for AI governance.",
    },
    # ---- Stage 6 / Custom Thesis Draft ----
    {
        "id": "en_w_custom",
        "language_code": "en",
        "stage": 6,
        "stage_label": "Свободная тема • Черновик для JKU / Бакалаврской",
        "level": "B2–C1",
        "min_words": 100,
        "max_words": 800,
        "title": "Своя академическая тема или раздел работы",
        "subtitle": "Напишите свой абзац, эссе, отчёт по лабораторной или черновик раздела бакалаврской — получите академический разбор",
        "prompt_ru": "Укажите свою тему ниже (например, черновик отчёта по курсу Machine Learning или введение к будущему исследованию) и напишите связный академический текст. Система проверит структуру, связность, стиль, hedging и грамматику.",
        "checklist": [
            "Чёткая структура по абзацам (1 абзац = 1 ключевая мысль)",
            "Формальный академический регистр (без don't / stuff / very good)",
            "Логические связки между предложениями и абзацами",
            "Точная предметная терминология",
        ],
        "target_connectors": ["however", "therefore", "furthermore", "consequently", "whereas", "nevertheless", "despite"],
        "sample_outline": "Сформулируйте тезис → раскройте аргументы с примерами → укажите ограничения → подведите итог.",
    },
    # ---- German Starter Academic Writing Task ----
    {
        "id": "de_w_stage1_absatz",
        "language_code": "de",
        "stage": 1,
        "stage_label": "Этап 1 • Wissenschaftlicher Absatz (DE)",
        "level": "B2",
        "min_words": 70,
        "max_words": 130,
        "title": "Chancen und Risiken von KI im Universitätsstudium",
        "subtitle": "Стартовая практика академического абзаца на немецком языке",
        "prompt_ru": "Напишите связный академический абзац на немецком (70–130 слов) о преимуществах и рисках использования искусственного интеллекта в учёбе. Используйте связки (darüber hinaus, im Gegensatz dazu, zusammenfassend).",
        "checklist": [
            "Сформулируйте главный тезис в первом предложении",
            "Укажите один плюс и один риск использования AI в вузе",
            "Используйте минимум 2 академические связки на немецком",
        ],
        "target_connectors": ["darüber hinaus", "im gegensatz dazu", "jedoch", "deshalb", "zusammenfassend", "außerdem"],
        "sample_outline": "1) Einleitungssatz\n2) Vorteil (Effizienz, personalisiertes Lernen)\n3) Risiko (Abhängigkeit, fehlende Tiefe)\n4) Kurzes Fazit",
    },
]
