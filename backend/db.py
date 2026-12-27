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
    from backend.seed_data.en_expanded_units import EXPANDED_EN_EXERCISES, EXPANDED_EN_TOPICS, EXPANDED_EN_VOCABULARY
    from backend.seed_data.en_collocations_idioms import EXPANDED_COLLOCATIONS_IDIOMS
    from backend.seed_data.en_extra_drills import EXTRA_DRILLS
    from backend.seed_data.en_lexical_units import LEXICAL_EXERCISES, LEXICAL_TOPICS, LEXICAL_VOCABULARY
    from backend.seed_data.en_c2_units import C2_EXERCISES, C2_TOPICS, C2_VOCABULARY
    from backend.seed_data.en_jku_ai import JKU_TOPICS, JKU_EXERCISES
    from backend.seed_data.en_vocab import EN_VOCABULARY
    from backend.seed_data.en_unit_vocab import UNIT_STARTER_VOCABULARY
    from backend.seed_data.de_starter import DE_TOPICS, DE_EXERCISES, DE_VOCABULARY

    conn = get_connection(db_path)
    cur = conn.cursor()

    all_topics = EN_TOPICS + EXPANDED_EN_TOPICS + JKU_TOPICS + LEXICAL_TOPICS + C2_TOPICS + DE_TOPICS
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

    all_exercises = EN_EXERCISES + EXPANDED_EN_EXERCISES + JKU_EXERCISES + DE_EXERCISES + EXTRA_DRILLS + LEXICAL_EXERCISES + C2_EXERCISES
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

    all_vocab = UNIT_STARTER_VOCABULARY + EN_VOCABULARY + EXPANDED_EN_VOCABULARY + EXPANDED_COLLOCATIONS_IDIOMS + LEXICAL_VOCABULARY + C2_VOCABULARY + DE_VOCABULARY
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


def export_all_data(db_path: str = DB_PATH) -> Dict[str, Any]:
    conn = get_connection(db_path)
    data = {
        "exported_at": datetime.now(timezone.utc).isoformat(),
        "settings": {
            r["key"]: ("" if ("api_key" in r["key"] or "token" in r["key"]) else r["value"])
            for r in conn.execute("SELECT key, value FROM settings").fetchall()
        },
        "custom_topics": [dict(r) for r in conn.execute("SELECT * FROM topics WHERE is_custom = 1").fetchall()],
        "custom_exercises": [dict(r) for r in conn.execute("SELECT * FROM exercises WHERE is_custom = 1").fetchall()],
        "exercise_progress": [dict(r) for r in conn.execute("SELECT * FROM exercise_progress").fetchall()],
        "vocabulary": [dict(r) for r in conn.execute("SELECT * FROM vocabulary").fetchall()],
        "error_journal": [dict(r) for r in conn.execute("SELECT * FROM error_journal").fetchall()],
        "daily_activity": [dict(r) for r in conn.execute("SELECT * FROM daily_activity").fetchall()],
        "writing_submissions": [dict(r) for r in conn.execute("SELECT * FROM writing_submissions").fetchall()],
    }
    conn.close()
    return data
