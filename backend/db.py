"""
SQLite Database Layer for the Multilingual Language Learning App.
Supports:
- Multiple languages (language_code: 'en', 'de', etc.)
- Courses, topics, lessons, and rich exercise items
- Personal Vocabulary with SM-2 Spaced Repetition (SRS)
- Error Journal with automatic categorization & 3-day rehabilitation rule
- Practice Sessions & Daily Activity Tracking (streaks, XP, minutes)
- AI Roleplay Chat Sessions & Messages
- User Settings (editable brand name, theme, active language, Gemini/OpenAI/Ollama config)
"""

import json
import os
import sqlite3
from datetime import date, datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "app.db")


def get_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    return conn


def init_db(db_path: str = DB_PATH) -> None:
    conn = get_connection(db_path)
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS topics (
            id TEXT PRIMARY KEY,
            language_code TEXT NOT NULL,
            track TEXT NOT NULL,            -- 'cefr', 'grammar', 'jku_ai', 'speaking', 'custom'
            level TEXT NOT NULL,            -- 'A0','A1','A2','B1','B2','C1','Uni'
            category TEXT NOT NULL,         -- e.g. 'Conditionals', 'AI & ML', 'Math'
            title TEXT NOT NULL,
            subtitle TEXT DEFAULT '',
            icon TEXT DEFAULT 'book',
            theory_md TEXT DEFAULT '',
            key_patterns_json TEXT DEFAULT '[]',
            sort_order INTEGER DEFAULT 0,
            is_custom INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS exercises (
            id TEXT PRIMARY KEY,
            topic_id TEXT NOT NULL,
            language_code TEXT NOT NULL,
            prompt_ru TEXT NOT NULL,
            target_text TEXT NOT NULL,
            alternatives_json TEXT DEFAULT '[]',
            native_variant TEXT DEFAULT '',
            hint TEXT DEFAULT '',
            explanation_ru TEXT DEFAULT '',
            error_category TEXT DEFAULT 'Грамматика',
            cloze_sentence TEXT DEFAULT '',
            cloze_answer TEXT DEFAULT '',
            difficulty TEXT DEFAULT 'B1',
            is_custom INTEGER DEFAULT 0,
            FOREIGN KEY (topic_id) REFERENCES topics(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS exercise_progress (
            exercise_id TEXT PRIMARY KEY,
            language_code TEXT NOT NULL,
            attempts INTEGER DEFAULT 0,
            correct_count INTEGER DEFAULT 0,
            last_correct INTEGER DEFAULT 0,
            last_practiced_at TEXT,
            FOREIGN KEY (exercise_id) REFERENCES exercises(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language_code TEXT NOT NULL,
            term TEXT NOT NULL,
            translation_ru TEXT NOT NULL,
            ipa TEXT DEFAULT '',
            part_of_speech TEXT DEFAULT '',
            gender TEXT DEFAULT '',          -- For German: 'der', 'die', 'das'
            plural_form TEXT DEFAULT '',
            verb_forms TEXT DEFAULT '',
            example_target TEXT DEFAULT '',
            example_ru TEXT DEFAULT '',
            topic_tag TEXT DEFAULT 'General',
            level TEXT DEFAULT 'B1',
            is_custom INTEGER DEFAULT 0,
            -- SM-2 SRS fields
            repetitions INTEGER DEFAULT 0,
            ease_factor REAL DEFAULT 2.5,
            interval_days INTEGER DEFAULT 0,
            next_review_date TEXT DEFAULT CURRENT_DATE,
            last_reviewed_at TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(language_code, term)
        );

        CREATE TABLE IF NOT EXISTS error_journal (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language_code TEXT NOT NULL,
            exercise_id TEXT DEFAULT '',
            source TEXT DEFAULT 'drill',     -- 'drill', 'chat', 'dictation', 'speaking'
            prompt_ru TEXT DEFAULT '',
            user_answer TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            category TEXT NOT NULL,          -- 'Артикли', 'Времена', 'Предлоги', 'Порядок слов', 'Орфография', 'Лексика', 'Конструкции'
            explanation_ru TEXT DEFAULT '',
            mistake_count INTEGER DEFAULT 1,
            rehab_streak INTEGER DEFAULT 0,  -- Needs 3 correct answers on distinct days to graduate
            last_rehab_date TEXT DEFAULT '',
            status TEXT DEFAULT 'active',    -- 'active', 'resolved'
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS daily_activity (
            activity_date TEXT NOT NULL,
            language_code TEXT NOT NULL,
            xp INTEGER DEFAULT 0,
            drills_completed INTEGER DEFAULT 0,
            words_reviewed INTEGER DEFAULT 0,
            speaking_turns INTEGER DEFAULT 0,
            minutes_spent REAL DEFAULT 0,
            PRIMARY KEY (activity_date, language_code)
        );

        CREATE TABLE IF NOT EXISTS chat_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language_code TEXT NOT NULL,
            scenario_id TEXT NOT NULL,
            scenario_title TEXT NOT NULL,
            level TEXT DEFAULT 'B1',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            role TEXT NOT NULL,              -- 'assistant' | 'user'
            content TEXT NOT NULL,
            translation_ru TEXT DEFAULT '',
            feedback_json TEXT DEFAULT '{}',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (session_id) REFERENCES chat_sessions(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS writing_submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language_code TEXT NOT NULL,
            task_id TEXT NOT NULL,
            task_title TEXT NOT NULL,
            stage INTEGER DEFAULT 1,
            level TEXT DEFAULT 'B2',
            text_content TEXT NOT NULL,
            word_count INTEGER DEFAULT 0,
            overall_score INTEGER DEFAULT 0,
            rubric_json TEXT DEFAULT '{}',
            feedback_json TEXT DEFAULT '{}',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """
    )

    # Safe migrations for SM-2 spaced repetition on passed textbook exercises
    for col_sql in (
        "ALTER TABLE exercise_progress ADD COLUMN srs_reps INTEGER DEFAULT 0",
        "ALTER TABLE exercise_progress ADD COLUMN srs_ease REAL DEFAULT 2.5",
        "ALTER TABLE exercise_progress ADD COLUMN srs_interval INTEGER DEFAULT 0",
        "ALTER TABLE exercise_progress ADD COLUMN srs_next_date TEXT DEFAULT ''",
    ):
        try:
            cur.execute(col_sql)
        except sqlite3.OperationalError:
            pass

    # Default settings (preserve existing if already set)
    default_settings = {
        "brand_name": "Pavlingo",
        "brand_tagline": "Personal Language Studio",
        "user_name": "Павел",
        "widget_no_safari": "true",
        "widget_show_art": "true",
        "startup_srs_warmup": "true",
        "theme": "system",
        "active_language": "en",
        "daily_goal_xp": "60",
        "daily_goal_minutes": "15",
        "daily_new_words_limit": "50",
        "daily_quest_target": "30",
        "goal_title": "Пройти весь учебник (A1 → C2 & JKU AI)",
        "goal_target_level": "C2",
        "goal_deadline": "",
        "goal_target_hours": "80",
        "goal_target_words": "642",
        "goal_target_topics": "30",
        "goal_target_drills": "1000",
        "widget_gist_token": "",
        "widget_gist_id": "",
        "ai_provider": "gemini",          # 'gemini', 'openai', 'ollama', 'offline'
        "gemini_api_key": os.environ.get("GEMINI_API_KEY", ""),
        "gemini_model": "gemini-3.5-flash-lite",
        "openai_api_key": os.environ.get("OPENAI_API_KEY", ""),
        "openai_model": "gpt-4o-mini",
        "ollama_url": "http://localhost:11434",
        "ollama_model": "llama3.1",
        "tts_accent_en": "en-US",
        "tts_accent_de": "de-DE",
        "tts_rate": "1.0",
        "auto_play_audio": "true",
    }
    for k, v in default_settings.items():
        cur.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", (k, v))

    conn.commit()
    conn.close()


def seed_initial_content(db_path: str = DB_PATH) -> None:
    """Populate rich EN courses, expanded Oxford/Harvard units, JKU AI tracks, vocabulary, and DE starter pack idempotently."""
    from backend.seed_data.en_courses import EN_TOPICS, EN_EXERCISES
    from backend.seed_data.en_a2_expanded import A2_EXTRA_TOPICS, A2_EXTRA_EXERCISES, A2_EXTRA_VOCABULARY
    from backend.seed_data.en_expanded_units import EXPANDED_EN_EXERCISES, EXPANDED_EN_TOPICS, EXPANDED_EN_VOCABULARY
    from backend.seed_data.en_collocations_idioms import EXPANDED_COLLOCATIONS_IDIOMS
    from backend.seed_data.en_extra_drills import EXTRA_DRILLS
    from backend.seed_data.en_mega_drills_1 import MEGA_DRILLS_PART1
    from backend.seed_data.en_mega_drills_2 import MEGA_DRILLS_PART2
    from backend.seed_data.en_lexical_units import LEXICAL_EXERCISES, LEXICAL_TOPICS, LEXICAL_VOCABULARY
    from backend.seed_data.en_c2_units import C2_EXERCISES, C2_TOPICS, C2_VOCABULARY
    from backend.seed_data.en_jku_ai import JKU_TOPICS, JKU_EXERCISES
    from backend.seed_data.en_vocab import EN_VOCABULARY
    from backend.seed_data.en_unit_vocab import UNIT_STARTER_VOCABULARY
    from backend.seed_data.en_oxford_decks import OXFORD_DECK_VOCABULARY
    from backend.seed_data.en_oxford_mega import OXFORD_MEGA_VOCABULARY
    from backend.seed_data.de_starter import DE_TOPICS, DE_EXERCISES, DE_VOCABULARY

    conn = get_connection(db_path)
    cur = conn.cursor()

    all_topics = EN_TOPICS + A2_EXTRA_TOPICS + EXPANDED_EN_TOPICS + JKU_TOPICS + LEXICAL_TOPICS + C2_TOPICS + DE_TOPICS
    for idx, t in enumerate(all_topics):
        cur.execute(
            """
            INSERT OR IGNORE INTO topics
            (id, language_code, track, level, category, title, subtitle, icon, theory_md, key_patterns_json, sort_order, is_custom)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
            """,
            (
                t["id"],
                t["language_code"],
                t["track"],
                t["level"],
                t["category"],
                t["title"],
                t.get("subtitle", ""),
                t.get("icon", "book"),
                t.get("theory_md", ""),
                json.dumps(t.get("key_patterns", []), ensure_ascii=False),
                t.get("sort_order", idx),
            ),
        )

    all_exercises = (
        EN_EXERCISES
        + A2_EXTRA_EXERCISES
        + EXPANDED_EN_EXERCISES
        + JKU_EXERCISES
        + DE_EXERCISES
        + EXTRA_DRILLS
        + MEGA_DRILLS_PART1
        + MEGA_DRILLS_PART2
        + LEXICAL_EXERCISES
        + C2_EXERCISES
    )
    for ex in all_exercises:
        cur.execute(
            """
            INSERT INTO exercises
            (id, topic_id, language_code, prompt_ru, target_text, alternatives_json, native_variant, hint, explanation_ru, error_category, cloze_sentence, cloze_answer, difficulty, is_custom)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
            ON CONFLICT(id) DO UPDATE SET
                hint = excluded.hint,
                explanation_ru = excluded.explanation_ru,
                error_category = excluded.error_category,
                cloze_sentence = excluded.cloze_sentence,
                cloze_answer = excluded.cloze_answer
            WHERE exercises.is_custom = 0
            """,
            (
                ex["id"],
                ex["topic_id"],
                ex["language_code"],
                ex["prompt_ru"],
                ex["target_text"],
                json.dumps(ex.get("alternatives", []), ensure_ascii=False),
                ex.get("native_variant", ""),
                ex.get("hint", ""),
                ex.get("explanation_ru", ""),
                ex.get("error_category", "Грамматика"),
                ex.get("cloze_sentence", ""),
                ex.get("cloze_answer", ""),
                ex.get("difficulty", "B1"),
            ),
        )

    all_vocab = (
        UNIT_STARTER_VOCABULARY
        + A2_EXTRA_VOCABULARY
        + EN_VOCABULARY
        + EXPANDED_EN_VOCABULARY
        + EXPANDED_COLLOCATIONS_IDIOMS
        + LEXICAL_VOCABULARY
        + C2_VOCABULARY
        + OXFORD_DECK_VOCABULARY
        + OXFORD_MEGA_VOCABULARY
        + DE_VOCABULARY
    )
    today_str = date.today().isoformat()
    for v in all_vocab:
        cur.execute(
            """
            INSERT OR IGNORE INTO vocabulary
            (language_code, term, translation_ru, ipa, part_of_speech, gender, plural_form, verb_forms, example_target, example_ru, topic_tag, level, is_custom, next_review_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?)
            """,
            (
                v["language_code"],
                v["term"],
                v["translation_ru"],
                v.get("ipa", ""),
                v.get("part_of_speech", ""),
                v.get("gender", ""),
                v.get("plural_form", ""),
                v.get("verb_forms", ""),
                v.get("example_target", ""),
                v.get("example_ru", ""),
                v.get("topic_tag", "General"),
                v.get("level", "B1"),
                today_str,
            ),
        )

    conn.commit()
    conn.close()


# ---- Settings Helpers ----

def get_settings(db_path: str = DB_PATH) -> Dict[str, str]:
    conn = get_connection(db_path)
    rows = conn.execute("SELECT key, value FROM settings").fetchall()
    conn.close()
    return {r["key"]: r["value"] for r in rows}


def update_settings(updates: Dict[str, Any], db_path: str = DB_PATH) -> Dict[str, str]:
    conn = get_connection(db_path)
    for k, v in updates.items():
        if v is None:
            continue
        conn.execute(
            "INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (str(k), str(v)),
        )
    conn.commit()
    conn.close()
    return get_settings(db_path)


# ---- Activity & Streak Helpers ----

def record_activity(
    language_code: str,
    xp: int = 0,
    drills: int = 0,
    words: int = 0,
    speaking: int = 0,
    minutes: float = 0.0,
    db_path: str = DB_PATH,
) -> None:
    today_str = date.today().isoformat()
    conn = get_connection(db_path)
    conn.execute(
        """
        INSERT INTO daily_activity (activity_date, language_code, xp, drills_completed, words_reviewed, speaking_turns, minutes_spent)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(activity_date, language_code) DO UPDATE SET
            xp = xp + excluded.xp,
            drills_completed = drills_completed + excluded.drills_completed,
            words_reviewed = words_reviewed + excluded.words_reviewed,
            speaking_turns = speaking_turns + excluded.speaking_turns,
            minutes_spent = minutes_spent + excluded.minutes_spent
        """,
        (today_str, language_code, xp, drills, words, speaking, minutes),
    )
    conn.commit()
    conn.close()


def calculate_streak(language_code: str, db_path: str = DB_PATH) -> int:
    conn = get_connection(db_path)
    rows = conn.execute(
        """
        SELECT DISTINCT activity_date FROM daily_activity
        WHERE language_code = ? AND (xp > 0 OR drills_completed > 0 OR words_reviewed > 0 OR speaking_turns > 0)
        ORDER BY activity_date DESC
        """,
        (language_code,),
    ).fetchall()
    conn.close()

    if not rows:
        return 0

    active_dates = {r["activity_date"] for r in rows}
    today = date.today()
    streak = 0
    cursor_day = today
    # Allow streak to continue if user practiced yesterday and hasn't finished today yet
    if cursor_day.isoformat() not in active_dates:
        yesterday = today - timedelta(days=1)
        if yesterday.isoformat() in active_dates:
            cursor_day = yesterday
        else:
            return 0

    while cursor_day.isoformat() in active_dates:
        streak += 1
        cursor_day -= timedelta(days=1)
    return streak


def get_last_active_date(language_code: str, db_path: str = DB_PATH) -> str:
    conn = get_connection(db_path)
    row = conn.execute(
        """
        SELECT MAX(activity_date) AS last_date FROM daily_activity
        WHERE language_code = ? AND (xp > 0 OR drills_completed > 0 OR words_reviewed > 0 OR speaking_turns > 0)
        """,
        (language_code,),
    ).fetchone()
    conn.close()
    return (row["last_date"] or "") if row else ""


# ---- SM-2 Spaced Repetition ----

def review_vocab_card(vocab_id: int, quality: int, db_path: str = DB_PATH) -> Optional[Dict[str, Any]]:
    """
    Adaptive Spaced Repetition (7 -> 14 -> 30 -> 60 -> 120 days when error-free; shrinks on mistake).
    quality:
      1 (Ошибка / Again)   -> shrinks interval (60->7, 30->7, 14->3, 7->2, new->1 day)
      2 (Трудно / С ошибкой в сессии) -> short cautious interval (1-7 days)
      3 (Хорошо / Без ошибок) -> advances along 7 -> 14 -> 30 -> 60 -> 120 day ladder
      4 (Отлично / Без ошибок) -> advances along 7 -> 14 -> 30 -> 60 -> 120 day ladder
    """
    q_map = {1: 1, 2: 3, 3: 4, 4: 5}
    q = q_map.get(quality, 4)

    conn = get_connection(db_path)
    row = conn.execute("SELECT * FROM vocabulary WHERE id = ?", (vocab_id,)).fetchone()
    if not row:
        conn.close()
        return None

    reps = int(row["repetitions"] or 0)
    ef = float(row["ease_factor"] or 2.5)
    prev_interval = int(row["interval_days"] or 0)

    if quality <= 1:
        reps = 0
        if prev_interval >= 30:
            interval = 7
        elif prev_interval >= 14:
            interval = 3
        elif prev_interval >= 7:
            interval = 2
        else:
            interval = 1
    elif quality == 2:
        reps = max(1, reps)
        if prev_interval >= 30:
            interval = 7
        elif prev_interval >= 14:
            interval = 4
        elif prev_interval >= 7:
            interval = 3
        else:
            interval = 2
    elif quality >= 5:
        # "Уже знаю — пропустить": immediately schedule 60 days ahead (or 120d if already >= 60d)
        interval = 120 if prev_interval >= 60 else 60
        reps = max(4, reps + 1)
    else:
        # Error-free pass: 7 -> 14 -> 30 -> 60 -> 120 -> 180 days
        if prev_interval < 7:
            interval = 7
        elif prev_interval < 14:
            interval = 14
        elif prev_interval < 30:
            interval = 30
        elif prev_interval < 60:
            interval = 60
        elif prev_interval < 120:
            interval = 120
        else:
            interval = min(180, prev_interval + 60)
        reps += 1

    ef = max(1.3, ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)))
    next_date = (date.today() + timedelta(days=interval)).isoformat()
    now_iso = datetime.now(timezone.utc).isoformat()

    conn.execute(
        """
        UPDATE vocabulary
        SET repetitions = ?, ease_factor = ?, interval_days = ?, next_review_date = ?, last_reviewed_at = ?
        WHERE id = ?
        """,
        (reps, round(ef, 2), interval, next_date, now_iso, vocab_id),
    )
    conn.commit()
    updated = dict(conn.execute("SELECT * FROM vocabulary WHERE id = ?", (vocab_id,)).fetchone())
    conn.close()

    record_activity(updated["language_code"], xp=5 if quality >= 3 else 2, words=1, minutes=0.35, db_path=db_path)
    return updated


def review_exercise_srs(exercise_id: str, quality: int, db_path: str = DB_PATH) -> Optional[Dict[str, Any]]:
    """SM-2 Spaced Repetition update for already-practiced Textbook phrases/sentences."""
    q_map = {1: 1, 2: 3, 3: 4, 4: 5}
    q = q_map.get(quality, 4)

    conn = get_connection(db_path)
    row = conn.execute("SELECT * FROM exercise_progress WHERE exercise_id = ?", (exercise_id,)).fetchone()
    if not row:
        ex_row = conn.execute("SELECT language_code FROM exercises WHERE id = ?", (exercise_id,)).fetchone()
        if not ex_row:
            conn.close()
            return None
        lang = ex_row["language_code"]
        reps, ef, interval = 0, 2.5, 0
    else:
        lang = row["language_code"]
        reps = int(row["srs_reps"] or 0)
        ef = float(row["srs_ease"] or 2.5)
        interval = int(row["srs_interval"] or 0)

    if q < 3:
        reps = 0
        interval = 0
    else:
        if reps == 0:
            interval = 1 if quality != 4 else 4
        elif reps == 1:
            interval = 4 if quality == 3 else (2 if quality == 2 else 7)
        else:
            mult = 1.2 if quality == 2 else (1.3 if quality == 4 else 1.0)
            interval = max(1, round(interval * ef * mult))
        reps += 1

    ef = max(1.3, ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)))
    next_date = (date.today() + timedelta(days=interval)).isoformat()
    now_iso = datetime.now(timezone.utc).isoformat()

    conn.execute(
        """
        INSERT INTO exercise_progress (exercise_id, language_code, attempts, correct_count, last_correct, last_practiced_at, srs_reps, srs_ease, srs_interval, srs_next_date)
        VALUES (?, ?, 1, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(exercise_id) DO UPDATE SET
            attempts = attempts + 1,
            correct_count = correct_count + excluded.correct_count,
            last_correct = excluded.last_correct,
            last_practiced_at = excluded.last_practiced_at,
            srs_reps = excluded.srs_reps,
            srs_ease = excluded.srs_ease,
            srs_interval = excluded.srs_interval,
            srs_next_date = excluded.srs_next_date
        """,
        (exercise_id, lang, 1 if quality >= 3 else 0, 1 if quality >= 3 else 0, now_iso, reps, round(ef, 2), interval, next_date),
    )
    conn.commit()
    updated = dict(conn.execute("SELECT * FROM exercise_progress WHERE exercise_id = ?", (exercise_id,)).fetchone())
    conn.close()

    record_activity(lang, xp=5 if quality >= 3 else 2, drills=1, minutes=0.35, db_path=db_path)
    return updated


# ---- Error Journal & 3-Day Rehabilitation ----

def log_error(
    language_code: str,
    user_answer: str,
    correct_answer: str,
    category: str,
    prompt_ru: str = "",
    explanation_ru: str = "",
    exercise_id: str = "",
    source: str = "drill",
    db_path: str = DB_PATH,
) -> Dict[str, Any]:
    conn = get_connection(db_path)
    existing = conn.execute(
        """
        SELECT * FROM error_journal
        WHERE language_code = ? AND lower(correct_answer) = lower(?) AND status = 'active'
        LIMIT 1
        """,
        (language_code, correct_answer.strip()),
    ).fetchone()

    now_iso = datetime.now(timezone.utc).isoformat()
    if existing:
        conn.execute(
            """
            UPDATE error_journal
            SET user_answer = ?, mistake_count = mistake_count + 1, rehab_streak = 0,
                category = ?, explanation_ru = COALESCE(NULLIF(?, ''), explanation_ru), updated_at = ?
            WHERE id = ?
            """,
            (user_answer.strip(), category, explanation_ru, now_iso, existing["id"]),
        )
        err_id = existing["id"]
    else:
        cur = conn.execute(
            """
            INSERT INTO error_journal
            (language_code, exercise_id, source, prompt_ru, user_answer, correct_answer, category, explanation_ru, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                language_code,
                exercise_id,
                source,
                prompt_ru,
                user_answer.strip(),
                correct_answer.strip(),
                category,
                explanation_ru,
                now_iso,
            ),
        )
        err_id = cur.lastrowid

    conn.commit()
    item = dict(conn.execute("SELECT * FROM error_journal WHERE id = ?", (err_id,)).fetchone())
    conn.close()
    return item


def rehabilitate_error(error_id: int, is_correct: bool, db_path: str = DB_PATH) -> Optional[Dict[str, Any]]:
    """3-day rehabilitation rule: error resolves after 3 correct answers on distinct days (or explicit force)."""
    conn = get_connection(db_path)
    row = conn.execute("SELECT * FROM error_journal WHERE id = ?", (error_id,)).fetchone()
    if not row:
        conn.close()
        return None

    today_str = date.today().isoformat()
    now_iso = datetime.now(timezone.utc).isoformat()
    rehab_streak = row["rehab_streak"]
    status = row["status"]
    last_rehab = row["last_rehab_date"]

    if is_correct:
        if last_rehab != today_str:
            rehab_streak += 1
            last_rehab = today_str
        if rehab_streak >= 3:
            status = "resolved"
    else:
        rehab_streak = 0
        status = "active"

    conn.execute(
        """
        UPDATE error_journal
        SET rehab_streak = ?, last_rehab_date = ?, status = ?, updated_at = ?
        WHERE id = ?
        """,
        (rehab_streak, last_rehab, status, now_iso, error_id),
    )
    conn.commit()
    updated = dict(conn.execute("SELECT * FROM error_journal WHERE id = ?", (error_id,)).fetchone())
    conn.close()
    return updated


SYNC_EXCLUDED_SETTING_KEYS = {
    "gemini_api_key",
    "openai_api_key",
    "widget_gist_token",
    "widget_gist_id",
    "tts_voice_en",
    "tts_voice_de",
    "tts_accent_en",
    "tts_accent_de",
    "theme",
}


def _merge_textbook_progress(local_raw: str, remote_raw: str) -> tuple[str, bool]:
    try:
        loc = json.loads(local_raw or "{}") or {}
    except Exception:
        loc = {}
    try:
        rem = json.loads(remote_raw or "{}") or {}
    except Exception:
        rem = {}

    changed = False
    merged = dict(loc)
    for k, rv in rem.items():
        if not isinstance(rv, dict):
            continue
        lv = merged.get(k)
        if not isinstance(lv, dict):
            merged[k] = dict(rv)
            changed = True
            continue
        if k.startswith("__loc_"):
            # Keep whichever bookmark has the newer updatedAt timestamp
            if int(rv.get("updatedAt") or 0) > int(lv.get("updatedAt") or 0):
                merged[k] = dict(rv)
                changed = True
        else:
            nv = dict(lv)
            for bkey in ("theory_read", "examples_seen", "reading_done", "listening_done", "quiz_passed", "writing_done", "vocab_studied"):
                if rv.get(bkey) and not nv.get(bkey):
                    nv[bkey] = True
                    changed = True
            for nkey in ("quiz_score", "writing_best_score"):
                if int(rv.get(nkey) or 0) > int(nv.get(nkey) or 0):
                    nv[nkey] = int(rv.get(nkey) or 0)
                    changed = True
            merged[k] = nv
    return json.dumps(merged, ensure_ascii=False), changed


def export_all_data(db_path: str = DB_PATH) -> Dict[str, Any]:
    conn = get_connection(db_path)
    vocab_rows = [
        dict(r)
        for r in conn.execute(
            """
            SELECT * FROM vocabulary
            WHERE is_custom = 1 OR last_reviewed_at IS NOT NULL OR repetitions > 0 OR interval_days > 0
            """
        ).fetchall()
    ]
    ws_rows = []
    for r in conn.execute("SELECT * FROM writing_submissions ORDER BY id DESC LIMIT 120").fetchall():
        d = dict(r)
        d["rubric"] = json.loads(d.pop("rubric_json", "{}") or "{}")
        d["feedback"] = json.loads(d.pop("feedback_json", "{}") or "{}")
        ws_rows.append(d)

    data = {
        "schema_version": 2,
        "exported_at": datetime.now(timezone.utc).isoformat(),
        "settings": {
            r["key"]: r["value"]
            for r in conn.execute("SELECT key, value FROM settings").fetchall()
            if r["key"] not in SYNC_EXCLUDED_SETTING_KEYS and "api_key" not in r["key"] and "token" not in r["key"]
        },
        "custom_topics": [dict(r) for r in conn.execute("SELECT * FROM topics WHERE is_custom = 1").fetchall()],
        "custom_exercises": [dict(r) for r in conn.execute("SELECT * FROM exercises WHERE is_custom = 1").fetchall()],
        "exercise_progress": [dict(r) for r in conn.execute("SELECT * FROM exercise_progress").fetchall()],
        "vocab_progress": vocab_rows,
        "error_journal": [dict(r) for r in conn.execute("SELECT * FROM error_journal").fetchall()],
        "daily_activity": [dict(r) for r in conn.execute("SELECT * FROM daily_activity").fetchall()],
        "writing_submissions": ws_rows,
    }
    conn.close()
    return data


def merge_backup_data(payload: Dict[str, Any], db_path: str = DB_PATH) -> Dict[str, Any]:
    """Lossless, monotonic two-way merge of cloud/backup data into local SQLite."""
    conn = get_connection(db_path)
    cur = conn.cursor()

    merged_vocab = 0
    merged_exercises = 0
    merged_days = 0
    merged_writing = 0
    merged_errors = 0
    merged_topics = 0
    merged_settings = 0

    # 1. Custom Topics & Exercises
    for t in payload.get("custom_topics") or []:
        tid = (t.get("id") or "").strip()
        if not tid:
            continue
        kp = t.get("key_patterns_json")
        if kp is None:
            kp = json.dumps(t.get("key_patterns") or [], ensure_ascii=False)
        res = cur.execute(
            """
            INSERT OR IGNORE INTO topics
            (id, language_code, track, level, category, title, subtitle, icon, theory_md, key_patterns_json, sort_order, is_custom)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            """,
            (
                tid,
                t.get("language_code", "en"),
                t.get("track", "custom"),
                t.get("level", "B2"),
                t.get("category", "Мои материалы"),
                t.get("title", "Custom Topic"),
                t.get("subtitle", ""),
                t.get("icon", "sparkles"),
                t.get("theory_md", ""),
                kp,
                int(t.get("sort_order") or 99),
            ),
        )
        if res.rowcount > 0:
            merged_topics += 1

    for ex in payload.get("custom_exercises") or []:
        eid = (ex.get("id") or "").strip()
        if not eid:
            continue
        alts = ex.get("alternatives_json")
        if alts is None:
            alts = json.dumps(ex.get("alternatives") or [], ensure_ascii=False)
        cur.execute(
            """
            INSERT OR IGNORE INTO exercises
            (id, topic_id, language_code, prompt_ru, target_text, alternatives_json, native_variant, hint, explanation_ru, error_category, cloze_sentence, cloze_answer, difficulty, is_custom)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            """,
            (
                eid,
                ex.get("topic_id", ""),
                ex.get("language_code", "en"),
                ex.get("prompt_ru", ""),
                ex.get("target_text", ""),
                alts,
                ex.get("native_variant", ""),
                ex.get("hint", ""),
                ex.get("explanation_ru", ""),
                ex.get("error_category", "Конструкции"),
                ex.get("cloze_sentence", ""),
                ex.get("cloze_answer", ""),
                ex.get("difficulty", "B2"),
            ),
        )

    # 2. Daily Activity (monotonic MAX per language + date -> never loses drills/streak/XP)
    for d in payload.get("daily_activity") or []:
        lc = d.get("language_code", "en")
        ad = d.get("activity_date")
        if not ad:
            continue
        existing = cur.execute(
            "SELECT * FROM daily_activity WHERE language_code = ? AND activity_date = ?",
            (lc, ad),
        ).fetchone()
        r_xp = int(d.get("xp") or 0)
        r_dr = int(d.get("drills_completed") or 0)
        r_wr = int(d.get("words_reviewed") or 0)
        r_sp = int(d.get("speaking_turns") or 0)
        r_mn = float(d.get("minutes_spent") if d.get("minutes_spent") is not None else (d.get("minutes_studied") or 0.0))
        if not existing:
            cur.execute(
                """
                INSERT INTO daily_activity
                (language_code, activity_date, xp, drills_completed, words_reviewed, speaking_turns, minutes_spent)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (lc, ad, r_xp, r_dr, r_wr, r_sp, r_mn),
            )
            merged_days += 1
        else:
            n_xp = max(int(existing["xp"] or 0), r_xp)
            n_dr = max(int(existing["drills_completed"] or 0), r_dr)
            n_wr = max(int(existing["words_reviewed"] or 0), r_wr)
            n_sp = max(int(existing["speaking_turns"] or 0), r_sp)
            n_mn = max(float(existing["minutes_spent"] or 0.0), r_mn)
            if (n_xp, n_dr, n_wr, n_sp, round(n_mn, 2)) != (
                int(existing["xp"] or 0),
                int(existing["drills_completed"] or 0),
                int(existing["words_reviewed"] or 0),
                int(existing["speaking_turns"] or 0),
                round(float(existing["minutes_spent"] or 0.0), 2),
            ):
                cur.execute(
                    """
                    UPDATE daily_activity
                    SET xp = ?, drills_completed = ?, words_reviewed = ?, speaking_turns = ?, minutes_spent = ?
                    WHERE language_code = ? AND activity_date = ?
                    """,
                    (n_xp, n_dr, n_wr, n_sp, n_mn, lc, ad),
                )
                merged_days += 1

    # 3. Exercise Progress (monotonic MAX attempts/correct + newest SRS state)
    raw_ep = payload.get("exercise_progress") or []
    if isinstance(raw_ep, dict):
        ep_list = [{"exercise_id": k, **v} for k, v in raw_ep.items() if isinstance(v, dict)]
    else:
        ep_list = raw_ep
    for ep in ep_list:
        eid = (ep.get("exercise_id") or "").strip()
        if not eid:
            continue
        existing = cur.execute("SELECT * FROM exercise_progress WHERE exercise_id = ?", (eid,)).fetchone()
        r_att = int(ep.get("attempts") or 0)
        r_cor = int(ep.get("correct_count") or 0)
        r_ts = str(ep.get("last_practiced_at") or "")
        if not existing:
            cur.execute(
                """
                INSERT INTO exercise_progress
                (exercise_id, language_code, attempts, correct_count, last_practiced_at, srs_reps, srs_ease, srs_interval, srs_next_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    eid,
                    ep.get("language_code", "en"),
                    r_att,
                    r_cor,
                    r_ts or None,
                    int(ep.get("srs_reps") or 0),
                    float(ep.get("srs_ease") or 2.5),
                    int(ep.get("srs_interval") or 0),
                    str(ep.get("srs_next_date") or ""),
                ),
            )
            merged_exercises += 1
        else:
            l_ts = str(existing["last_practiced_at"] or "")
            n_att = max(int(existing["attempts"] or 0), r_att)
            n_cor = max(int(existing["correct_count"] or 0), r_cor)
            use_remote_srs = r_ts > l_ts or (not existing["srs_next_date"] and bool(ep.get("srs_next_date")))
            n_reps = int(ep.get("srs_reps") or 0) if use_remote_srs else int(existing["srs_reps"] or 0)
            n_ease = float(ep.get("srs_ease") or 2.5) if use_remote_srs else float(existing["srs_ease"] or 2.5)
            n_int = int(ep.get("srs_interval") or 0) if use_remote_srs else int(existing["srs_interval"] or 0)
            n_next = str(ep.get("srs_next_date") or "") if use_remote_srs else str(existing["srs_next_date"] or "")
            n_ts = max(l_ts, r_ts) or None
            if (n_att, n_cor, n_reps, n_int, n_next) != (
                int(existing["attempts"] or 0),
                int(existing["correct_count"] or 0),
                int(existing["srs_reps"] or 0),
                int(existing["srs_interval"] or 0),
                str(existing["srs_next_date"] or ""),
            ):
                cur.execute(
                    """
                    UPDATE exercise_progress
                    SET attempts = ?, correct_count = ?, last_practiced_at = ?, srs_reps = ?, srs_ease = ?, srs_interval = ?, srs_next_date = ?
                    WHERE exercise_id = ?
                    """,
                    (n_att, n_cor, n_ts, n_reps, n_ease, n_int, n_next, eid),
                )
                merged_exercises += 1

    # 4. Vocabulary & SRS Progress (insert missing + keep newest review state)
    vocab_list = payload.get("vocab_progress") if payload.get("vocab_progress") is not None else (payload.get("vocabulary") or [])
    for v in vocab_list:
        term = (v.get("term") or "").strip()
        if not term:
            continue
        lc = v.get("language_code", "en")
        existing = cur.execute(
            "SELECT * FROM vocabulary WHERE language_code = ? AND lower(term) = lower(?) LIMIT 1",
            (lc, term),
        ).fetchone()
        r_ts = str(v.get("last_reviewed_at") or "")
        if not existing:
            cur.execute(
                """
                INSERT OR IGNORE INTO vocabulary
                (language_code, term, translation_ru, ipa, part_of_speech, gender, plural_form, verb_forms, example_target, example_ru, topic_tag, level, is_custom, repetitions, ease_factor, interval_days, next_review_date, last_reviewed_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    lc,
                    term,
                    v.get("translation_ru", ""),
                    v.get("ipa", ""),
                    v.get("part_of_speech", ""),
                    v.get("gender", ""),
                    v.get("plural_form", ""),
                    v.get("verb_forms", ""),
                    v.get("example_target", ""),
                    v.get("example_ru", ""),
                    v.get("topic_tag", "Мои слова"),
                    v.get("level", "B1"),
                    int(v.get("is_custom") if v.get("is_custom") is not None else 1),
                    int(v.get("repetitions") or 0),
                    float(v.get("ease_factor") or 2.5),
                    int(v.get("interval_days") or 0),
                    v.get("next_review_date") or date.today().isoformat(),
                    r_ts or None,
                ),
            )
            merged_vocab += 1
        else:
            l_ts = str(existing["last_reviewed_at"] or "")
            remote_has_review = bool(r_ts) or int(v.get("repetitions") or 0) > 0 or int(v.get("interval_days") or 0) > 0
            local_has_review = bool(l_ts) or int(existing["repetitions"] or 0) > 0 or int(existing["interval_days"] or 0) > 0
            if remote_has_review and (r_ts > l_ts or not local_has_review):
                cur.execute(
                    """
                    UPDATE vocabulary
                    SET repetitions = ?, ease_factor = ?, interval_days = ?, next_review_date = ?, last_reviewed_at = ?
                    WHERE id = ?
                    """,
                    (
                        int(v.get("repetitions") or 0),
                        float(v.get("ease_factor") or 2.5),
                        int(v.get("interval_days") or 0),
                        v.get("next_review_date") or existing["next_review_date"],
                        r_ts or existing["last_reviewed_at"],
                        existing["id"],
                    ),
                )
                merged_vocab += 1

    # 5. Writing Submissions (deduplicate by task_id + text snippet)
    existing_ws = {
        (r["task_id"], (r["text_content"] or "").strip()[:120])
        for r in cur.execute("SELECT task_id, text_content FROM writing_submissions").fetchall()
    }
    for ws in payload.get("writing_submissions") or []:
        tid = (ws.get("task_id") or "").strip()
        txt = (ws.get("text_content") or "").strip()
        if not tid or not txt:
            continue
        sig = (tid, txt[:120])
        if sig in existing_ws:
            continue
        existing_ws.add(sig)
        rub_j = ws.get("rubric_json") if isinstance(ws.get("rubric_json"), str) else json.dumps(ws.get("rubric") or {}, ensure_ascii=False)
        fb_j = ws.get("feedback_json") if isinstance(ws.get("feedback_json"), str) else json.dumps(ws.get("feedback") or {}, ensure_ascii=False)
        cur.execute(
            """
            INSERT INTO writing_submissions
            (language_code, task_id, task_title, stage, level, text_content, word_count, overall_score, rubric_json, feedback_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                ws.get("language_code", "en"),
                tid,
                ws.get("task_title", ""),
                int(ws.get("stage") or 1),
                ws.get("level", "B2"),
                txt,
                int(ws.get("word_count") or 0),
                int(ws.get("overall_score") or 0),
                rub_j,
                fb_j,
                ws.get("created_at") or datetime.now(timezone.utc).isoformat(),
            ),
        )
        merged_writing += 1

    # 6. Error Journal (match by language + correct_answer, keep newest state)
    for err in payload.get("error_journal") or []:
        ca = (err.get("correct_answer") or "").strip()
        if not ca:
            continue
        lc = err.get("language_code", "en")
        existing = cur.execute(
            "SELECT * FROM error_journal WHERE language_code = ? AND lower(correct_answer) = lower(?) LIMIT 1",
            (lc, ca),
        ).fetchone()
        r_ts = str(err.get("updated_at") or "")
        if not existing:
            cur.execute(
                """
                INSERT INTO error_journal
                (language_code, exercise_id, source, prompt_ru, user_answer, correct_answer, category, explanation_ru, mistake_count, rehab_streak, status, last_rehab_date, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    lc,
                    err.get("exercise_id", ""),
                    err.get("source", "drill"),
                    err.get("prompt_ru", ""),
                    err.get("user_answer", ""),
                    ca,
                    err.get("category", "Грамматика"),
                    err.get("explanation_ru", ""),
                    int(err.get("mistake_count") or 1),
                    int(err.get("rehab_streak") or 0),
                    err.get("status", "active"),
                    err.get("last_rehab_date"),
                    r_ts or datetime.now(timezone.utc).isoformat(),
                ),
            )
            merged_errors += 1
        else:
            l_ts = str(existing["updated_at"] or "")
            if r_ts > l_ts:
                cur.execute(
                    """
                    UPDATE error_journal
                    SET mistake_count = ?, rehab_streak = ?, status = ?, last_rehab_date = ?, updated_at = ?
                    WHERE id = ?
                    """,
                    (
                        max(int(existing["mistake_count"] or 1), int(err.get("mistake_count") or 1)),
                        int(err.get("rehab_streak") or 0),
                        err.get("status", existing["status"]),
                        err.get("last_rehab_date") or existing["last_rehab_date"],
                        r_ts,
                        existing["id"],
                    ),
                )
                merged_errors += 1

    # 7. Settings (deep-merge textbook_progress_json + goals; never touch local API keys/tokens/voices)
    rem_settings = payload.get("settings") or {}
    loc_settings = {r["key"]: r["value"] for r in cur.execute("SELECT key, value FROM settings").fetchall()}
    if "textbook_progress_json" in rem_settings:
        merged_tp, tp_changed = _merge_textbook_progress(
            loc_settings.get("textbook_progress_json", "{}"),
            rem_settings.get("textbook_progress_json", "{}"),
        )
        if tp_changed:
            cur.execute(
                "INSERT INTO settings (key, value) VALUES ('textbook_progress_json', ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (merged_tp,),
            )
            merged_settings += 1

    if "level_exams_json" in rem_settings:
        try:
            loc_ex = json.loads(loc_settings.get("level_exams_json", "{}") or "{}")
            rem_ex = json.loads(rem_settings.get("level_exams_json", "{}") or "{}")
        except Exception:
            loc_ex, rem_ex = {}, {}
        ex_changed = False
        for eid, rv in (rem_ex or {}).items():
            if not isinstance(rv, dict):
                continue
            lv = loc_ex.get(eid)
            if not isinstance(lv, dict) or int(rv.get("best_pct") or 0) > int(lv.get("best_pct") or 0) or (rv.get("passed") and not lv.get("passed")):
                loc_ex[eid] = {
                    **(lv if isinstance(lv, dict) else {}),
                    **rv,
                    "passed": bool((lv or {}).get("passed") or rv.get("passed")),
                    "best_pct": max(int((lv or {}).get("best_pct") or 0), int(rv.get("best_pct") or 0)),
                    "attempts": max(int((lv or {}).get("attempts") or 0), int(rv.get("attempts") or 0)),
                }
                ex_changed = True
        if ex_changed:
            cur.execute(
                "INSERT INTO settings (key, value) VALUES ('level_exams_json', ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (json.dumps(loc_ex, ensure_ascii=False),),
            )
            merged_settings += 1

    goal_keys = (
        "goal_title",
        "goal_target_level",
        "goal_deadline",
        "daily_quest_target",
        "goal_target_hours",
        "goal_target_words",
        "goal_target_topics",
        "goal_target_drills",
        "brand_name",
        "user_name",
    )
    for gk in goal_keys:
        val = rem_settings.get(gk)
        if val is not None and str(val).strip() != "" and loc_settings.get(gk) != str(val):
            # Adopt remote goal if local is still default or remote backup explicitly provides it
            cur.execute(
                "INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (gk, str(val)),
            )
            merged_settings += 1

    conn.commit()
    conn.close()
    total_changes = merged_vocab + merged_exercises + merged_days + merged_writing + merged_errors + merged_topics + merged_settings
    return {
        "ok": True,
        "changes": total_changes,
        "imported_vocab": merged_vocab,
        "merged_exercises": merged_exercises,
        "merged_days": merged_days,
        "merged_writing": merged_writing,
        "merged_errors": merged_errors,
        "merged_topics": merged_topics,
        "merged_settings": merged_settings,
    }
