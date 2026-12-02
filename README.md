# Pavlingo — Personal Language Studio (EN + DE)

Локальное Full-Stack веб- и мобильное (PWA) приложение в стиле macOS / iOS для изучения и практики иностранного языка:
* **English (EN)**: база `A0–B1`, продвинутая грамматика `B2–C1` (*Conditionals, Inversion, Connectors, Idioms & Phrasal Verbs, Articles & Prepositions*) и отдельный университетский трек **JKU Linz Artificial Intelligence** (*AI & ML, Linear Algebra & Calculus, Probability & Statistics, Algorithms & Data Structures, Academic English*).
* **Deutsch (DE)**: готовая мультиязычная архитектура и стартовый пакет (`der/die/das`, мн. ч., сильные глаголы, панель умлаутов `ä ö ü ß`).
* **Тренажёр 5-в-1**: Письмо (Smart Diff), Сборка из слов, Диктант на слух, Пропуски (Cloze), Голос / Shadowing.
* **AI-собеседник (Chatty-style)**: ролевые сценарии (включая *JKU Office Hours* и *ML Interview*) + гибридный режим (*Smart Offline* без ключей или живой **Google Gemini API** / **Ollama** / **OpenAI**).
* **Словарь (SM-2 SRS)**, **Журнал ошибок** (правило реабилитации за 3 дня) и **Студия загрузки конспектов** (`.txt`, `.md`, `.csv`).

## Запуск на Mac

1. Дважды кликните на `start.command` **или** запустите в терминале:
   ```bash
   python3 server.py --port 8765
   ```
2. Откройте в браузере: `http://localhost:8765`

## Установка на iPhone как приложение (PWA)

1. Убедитесь, что iPhone и Mac в одной Wi-Fi сети, а сервер запущен.
2. Посмотрите локальный адрес в консоли или в разделе **Настройки → Как заниматься на iPhone** (например, `http://192.168.1.42:8765`).
3. Откройте его в **Safari** → нажмите **«Поделиться»** → **«На экран „Домой“»**.

## Подключение Gemini API

В разделе **Настройки → Гибридный AI** вставьте бесплатный API-ключ из [Google AI Studio](https://aistudio.google.com/apikey) и выберите модель `gemini-2.5-flash` — это включит свободный живой AI-чат, проверку синонимов и автоматическую генерацию уроков из любых конспектов JKU.
