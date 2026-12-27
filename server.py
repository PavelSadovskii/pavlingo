#!/usr/bin/env python3
"""
Full-Stack Language Learning Studio Server (Pavlingo / LinguaFlow).
Zero external dependencies — uses Python stdlib ThreadingHTTPServer + SQLite + Hybrid Gemini/OpenAI/Ollama AI.
Run: python3 server.py [--port 8765] [--host 0.0.0.0]
"""

import argparse
import base64
import json
import mimetypes
import os
import random
import re
import socket
import sys
import uuid
from datetime import date, datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict, List, Optional
from urllib.parse import parse_qs, urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from backend import ai_service, db, evaluator, pdf_extractor, writing_evaluator
from backend.seed_data.en_scenarios import SCENARIOS
from backend.seed_data.textbook_chapters import TEXTBOOK_CHAPTERS
from backend.seed_data.writing_tasks import ACADEMIC_PHRASEBANK, WRITING_TASKS

mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("application/manifest+json", ".webmanifest")
mimetypes.add_type("application/json", ".json")
mimetypes.add_type("image/svg+xml", ".svg")


def get_lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def get_scenario_by_id(scenario_id: str) -> Optional[Dict[str, Any]]:
    for sc in SCENARIOS:
        if sc["id"] == scenario_id:
            return sc
    return None


def get_writing_task_by_id(task_id: str) -> Optional[Dict[str, Any]]:
    for t in WRITING_TASKS:
        if t["id"] == task_id:
            return t
    return None


def build_bootstrap(lang: str, db_path: str = db.DB_PATH) -> Dict[str, Any]:
    settings = db.get_settings(db_path)
    conn = db.get_connection(db_path)
    today_str = date.today().isoformat()

    # Today's activity
    today_row = conn.execute(
        "SELECT * FROM daily_activity WHERE activity_date = ? AND language_code = ?",
        (today_str, lang),
    ).fetchone()
    today_activity = dict(today_row) if today_row else {
        "activity_date": today_str,
        "language_code": lang,
        "xp": 0,
        "drills_completed": 0,
        "words_reviewed": 0,
        "speaking_turns": 0,
        "minutes_spent": 0.0,
    }

    # Weekly 7-day chart
    weekly = []
    day_names_ru = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    for i in range(6, -1, -1):
        d = date.today() - timedelta(days=i)
        d_str = d.isoformat()
        row = conn.execute(
            "SELECT xp, drills_completed, words_reviewed, speaking_turns, minutes_spent FROM daily_activity WHERE activity_date = ? AND language_code = ?",
            (d_str, lang),
        ).fetchone()
        weekly.append({
            "date": d_str,
            "label": day_names_ru[d.weekday()],
            "xp": row["xp"] if row else 0,
            "minutes": round(row["minutes_spent"], 1) if row else 0,
            "drills": row["drills_completed"] if row else 0,
        })

    # Counts & accuracy (with daily new-word limit for SRS)
    new_limit = max(1, int(settings.get("daily_new_words_limit", "50") or 50))
    vocab_total = conn.execute("SELECT COUNT(*) FROM vocabulary WHERE language_code = ?", (lang,)).fetchone()[0]
    due_reviews = conn.execute(
        "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND repetitions > 0 AND next_review_date <= ?",
        (lang, today_str),
    ).fetchone()[0]
    unseen_total = conn.execute(
        "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND repetitions = 0 AND last_reviewed_at IS NULL",
        (lang,),
    ).fetchone()[0]
    failed_today = conn.execute(
        "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND repetitions = 0 AND last_reviewed_at LIKE ?",
        (lang, f"{today_str}%"),
    ).fetchone()[0]
    introduced_today = conn.execute(
        "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND repetitions <= 1 AND last_reviewed_at LIKE ?",
        (lang, f"{today_str}%"),
    ).fetchone()[0]
    new_quota_left = max(0, new_limit - introduced_today)
    vocab_due = due_reviews + failed_today + min(unseen_total, new_quota_left)
    vocab_mastered = conn.execute(
        "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND repetitions >= 2",
        (lang,),
    ).fetchone()[0]
    vocab_studied = conn.execute(
        "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND repetitions >= 1",
        (lang,),
    ).fetchone()[0]

    cum_row = conn.execute(
        "SELECT COALESCE(SUM(minutes_spent), 0) AS mins, COALESCE(SUM(drills_completed), 0) AS dr, COALESCE(SUM(words_reviewed), 0) AS wr FROM daily_activity WHERE language_code = ?",
        (lang,),
    ).fetchone()
    total_minutes = round(float(cum_row["mins"] or 0), 1)
    total_drills = int(cum_row["dr"] or 0)
    total_words_reviewed = int(cum_row["wr"] or 0)

    active_errors = conn.execute(
        "SELECT COUNT(*) FROM error_journal WHERE language_code = ? AND status = 'active'",
        (lang,),
    ).fetchone()[0]
    resolved_errors = conn.execute(
        "SELECT COUNT(*) FROM error_journal WHERE language_code = ? AND status = 'resolved'",
        (lang,),
    ).fetchone()[0]
    writing_count = conn.execute(
        "SELECT COUNT(*) FROM writing_submissions WHERE language_code = ?",
        (lang,),
    ).fetchone()[0]

    prog_row = conn.execute(
        "SELECT COALESCE(SUM(attempts), 0) AS att, COALESCE(SUM(correct_count), 0) AS corr FROM exercise_progress WHERE language_code = ?",
        (lang,),
    ).fetchone()
    total_attempts = prog_row["att"]
    total_correct = prog_row["corr"]
    accuracy = round((total_correct / total_attempts) * 100) if total_attempts > 0 else 100

    # Topics with progress
    topic_rows = conn.execute(
        "SELECT * FROM topics WHERE language_code = ? ORDER BY sort_order ASC, created_at DESC",
        (lang,),
    ).fetchall()
    topics_out = []
    for t in topic_rows:
        td = dict(t)
        td["key_patterns"] = json.loads(td.pop("key_patterns_json", "[]") or "[]")
        ex_total = conn.execute("SELECT COUNT(*) FROM exercises WHERE topic_id = ?", (td["id"],)).fetchone()[0]
        ex_done = conn.execute(
            """
            SELECT COUNT(*) FROM exercises e
            JOIN exercise_progress p ON p.exercise_id = e.id
            WHERE e.topic_id = ? AND p.correct_count > 0
            """,
            (td["id"],),
        ).fetchone()[0]
        td["exercise_count"] = ex_total
        td["completed_count"] = ex_done
        td["progress_pct"] = round((ex_done / ex_total) * 100) if ex_total > 0 else 0
        ch = TEXTBOOK_CHAPTERS.get(td["id"])
        if ch:
            td["unit_number"] = ch.get("unit_number")
            td["part_title"] = ch.get("part_title", "")
            td["source_inspiration"] = ch.get("source_inspiration", "")
            td["reading_minutes"] = ch.get("reading_minutes", 4)
            td["has_textbook"] = True
        else:
            td["unit_number"] = None
            td["part_title"] = "Часть IV · Мои загруженные главы" if td.get("is_custom") else ""
            td["reading_minutes"] = 4
            td["has_textbook"] = False
        topics_out.append(td)

    # Count already-studied items due for Quizlet-style SRS Warm-up (studied vocab + passed textbook phrases)
    ex_due_srs = conn.execute(
        """
        SELECT COUNT(*) FROM exercise_progress
        WHERE language_code = ? AND correct_count > 0
          AND (srs_next_date != '' AND srs_next_date <= ?)
        """,
        (lang, today_str),
    ).fetchone()[0]
    studied_ex_total = conn.execute(
        "SELECT COUNT(*) FROM exercise_progress WHERE language_code = ? AND correct_count > 0",
        (lang,),
    ).fetchone()[0]
    srs_warmup_due = due_reviews + failed_today + ex_due_srs
    studied_total = vocab_studied + studied_ex_total

    # Error categories breakdown (with direct Textbook remediation links)
    cat_rows = conn.execute(
        """
        SELECT category, SUM(mistake_count) AS total, MAX(correct_answer) AS sample_target, MAX(exercise_id) AS sample_ex_id
        FROM error_journal
        WHERE language_code = ? AND status = 'active'
        GROUP BY category
        ORDER BY total DESC
        """,
        (lang,),
    ).fetchall()
    weak_spots = []
    for r in cat_rows:
        sample_topic_id = ""
        if r["sample_ex_id"]:
            ex_row = conn.execute("SELECT topic_id FROM exercises WHERE id = ?", (r["sample_ex_id"],)).fetchone()
            if ex_row:
                sample_topic_id = ex_row["topic_id"]
        weak_spots.append({
            "category": r["category"],
            "count": r["total"],
            "remediation": evaluator.suggest_remediation(
                r["category"],
                target_text=r["sample_target"] or "",
                topic_id=sample_topic_id,
                language_code=lang,
            ),
        })

    conn.close()

    streak = db.calculate_streak(lang, db_path)
    # Safe settings view (keep key status transparent)
    safe_settings = dict(settings)
    safe_settings["has_gemini_key"] = bool(settings.get("gemini_api_key", "").strip())
    safe_settings["has_openai_key"] = bool(settings.get("openai_api_key", "").strip())
    safe_settings["has_gist_token"] = bool(settings.get("widget_gist_token", "").strip())

    # Textbook-driven Measurable Goal & Daily Quest metrics
    tb_prog = {}
    try:
        tb_prog = json.loads(settings.get("textbook_progress_json", "{}") or "{}")
    except Exception:
        tb_prog = {}

    ordered_units = sorted(
        [t for t in topics_out if t.get("unit_number")],
        key=lambda t: t.get("unit_number") or 999,
    )
    def _unit_pct(t: Dict[str, Any]) -> int:
        tp = tb_prog.get(t["id"]) or {}
        score = (25 if tp.get("theory_read") else 0) + (25 if tp.get("quiz_passed") else 0) + round((t.get("progress_pct", 0) / 100.0) * 50)
        return max(t.get("progress_pct", 0), min(100, score))

    units_total = max(1, len(ordered_units) if ordered_units else len(topics_out))
    units_done = sum(1 for t in (ordered_units or topics_out) if _unit_pct(t) >= 80)
    units_left = max(0, units_total - units_done)
    units_pct = min(100, round((units_done / units_total) * 100))

    next_unit_obj = next((t for t in (ordered_units or topics_out) if _unit_pct(t) < 80), (ordered_units[0] if ordered_units else None))
    next_unit = {
        "id": next_unit_obj["id"],
        "unit_number": next_unit_obj.get("unit_number"),
        "title": next_unit_obj["title"],
        "level": next_unit_obj["level"],
    } if next_unit_obj else None

    part_ranges = [
        ("I", "A1–B1", [t for t in ordered_units if (t.get("unit_number") or 0) <= 7]),
        ("II", "B2", [t for t in ordered_units if 8 <= (t.get("unit_number") or 0) <= 13]),
        ("III", "C1", [t for t in ordered_units if 14 <= (t.get("unit_number") or 0) <= 17]),
        ("IV", "JKU AI", [t for t in ordered_units if 18 <= (t.get("unit_number") or 0) <= 22]),
        ("V", "Лексика B2–C1", [t for t in ordered_units if 23 <= (t.get("unit_number") or 0) <= 26]),
        ("VI", "C2 Proficiency", [t for t in ordered_units if (t.get("unit_number") or 0) >= 27]),
    ]
    parts_progress = []
    for code, lbl, plist in part_ranges:
        if not plist:
            continue
        pdone = sum(1 for t in plist if _unit_pct(t) >= 80)
        parts_progress.append({"code": code, "label": lbl, "done": pdone, "total": len(plist)})

    # Infer current CEFR level from completed textbook parts (A1 -> C2)
    p_map = {p["label"]: p for p in parts_progress}
    current_level = "A1"
    if units_done >= 2:
        current_level = "A2"
    if p_map.get("A1–B1") and p_map["A1–B1"]["done"] >= max(1, p_map["A1–B1"]["total"] - 1):
        current_level = "B1"
    if p_map.get("B2") and p_map["B2"]["done"] >= max(1, p_map["B2"]["total"] - 1):
        current_level = "B2"
    if p_map.get("C1") and p_map["C1"]["done"] >= max(1, p_map["C1"]["total"] - 1):
        current_level = "C1"
    if p_map.get("JKU AI") and p_map["JKU AI"]["done"] >= max(1, p_map["JKU AI"]["total"] - 1) and units_done >= 20:
        current_level = "C1+"
    if p_map.get("C2 Proficiency") and p_map["C2 Proficiency"]["done"] >= max(1, p_map["C2 Proficiency"]["total"] - 1) and units_done >= 26:
        current_level = "C2"

    # Vocabulary breakdown: Words, Idioms & Phrasal Verbs, Collocations & Expressions
    conn_v = db.get_connection(db_path)
    v_rows = conn_v.execute("SELECT term, part_of_speech, topic_tag, repetitions FROM vocabulary WHERE language_code = ?", (lang,)).fetchall()
    conn_v.close()
    idiom_rows = [r for r in v_rows if "idiom" in (r["part_of_speech"] or "").lower() or "phrasal" in (r["part_of_speech"] or "").lower() or "идиом" in (r["topic_tag"] or "").lower()]
    colloc_rows = [
        r for r in v_rows
        if r not in idiom_rows and (
            any(k in (r["part_of_speech"] or "").lower() for k in ("collocation", "construction", "phrase", "connector", "modal"))
            or " " in (r["term"] or "").strip()
        )
    ]
    idioms_total = len(idiom_rows)
    idioms_done = sum(1 for r in idiom_rows if (r["repetitions"] or 0) >= 1)
    idioms_left = max(0, idioms_total - idioms_done)
    idioms_pct = min(100, round((idioms_done / idioms_total) * 100)) if idioms_total else 100

    collocations_total = len(colloc_rows)
    collocations_done = sum(1 for r in colloc_rows if (r["repetitions"] or 0) >= 1)
    collocations_left = max(0, collocations_total - collocations_done)
    collocations_pct = min(100, round((collocations_done / collocations_total) * 100)) if collocations_total else 100

    daily_target = max(5, int(float(settings.get("daily_quest_target", "30") or 30)))
    daily_min_credit = min(15, daily_target)
    daily_done = int(today_activity.get("drills_completed", 0)) + int(today_activity.get("words_reviewed", 0)) + int(today_activity.get("speaking_turns", 0))
    daily_remaining = max(0, daily_target - daily_done)
    daily_pct = min(100, round((daily_done / daily_target) * 100)) if daily_target else 100
    day_credited = daily_done >= daily_min_credit

    is_default_title = (settings.get("goal_title", "") or "") in ("", "Уверенный C1 для учёбы в JKU AI", "Пройти весь учебник (A1 → C1+ & JKU AI)")
    raw_hours_setting = settings.get("goal_target_hours", "80") or "80"
    hours_target = max(1.0, float("80" if raw_hours_setting in ("60", "120") and is_default_title else raw_hours_setting))
    hours_done = round(total_minutes / 60.0, 1)
    hours_left = round(max(0.0, hours_target - hours_done), 1)
    hours_pct = min(100, round((hours_done / hours_target) * 100))

    raw_words_setting = settings.get("goal_target_words", "")
    words_target = max(10, int(float(str(vocab_total) if raw_words_setting in ("", "1000", "286", "540", "588") and vocab_total > 0 else (raw_words_setting or max(10, vocab_total)))))
    words_done = vocab_studied
    words_left = max(0, words_target - words_done)
    words_pct = min(100, round((words_done / words_target) * 100))

    raw_topics_setting = settings.get("goal_target_topics", "")
    topics_target = units_total if raw_topics_setting in ("", "14", "22", "26") else max(1, int(float(raw_topics_setting)))
    topics_done = units_done
    topics_left = max(0, topics_target - topics_done)
    topics_pct = min(100, round((topics_done / topics_target) * 100))

    drills_target = max(20, int(float(settings.get("goal_target_drills", "1000") or 1000)))
    drills_done = total_drills
    drills_left = max(0, drills_target - drills_done)
    drills_pct = min(100, round((drills_done / drills_target) * 100))

    overall_pct = round((units_pct * 0.4 + hours_pct * 0.2 + words_pct * 0.2 + idioms_pct * 0.1 + collocations_pct * 0.1))
    deadline_str = (settings.get("goal_deadline", "") or "").strip()
    days_to_deadline = None
    est_daily_minutes_needed = None
    if deadline_str:
        try:
            d_obj = date.fromisoformat(deadline_str)
            days_to_deadline = max(0, (d_obj - date.today()).days)
            if days_to_deadline > 0 and hours_left > 0:
                est_daily_minutes_needed = round((hours_left * 60.0) / days_to_deadline)
        except Exception:
            days_to_deadline = None

    raw_title = settings.get("goal_title", "") or ""
    effective_title = "Пройти весь учебник (A1 → C2 & JKU AI)" if is_default_title else raw_title
    raw_target_lvl = settings.get("goal_target_level", "C2") or "C2"
    target_level = "C2" if (is_default_title and raw_target_lvl == "C1+") else raw_target_lvl

    goal_progress = {
        "title": effective_title,
        "current_level": current_level,
        "target_level": target_level,
        "deadline": deadline_str,
        "days_to_deadline": days_to_deadline,
        "est_daily_minutes_needed": est_daily_minutes_needed,
        "daily_done": daily_done,
        "daily_target": daily_target,
        "daily_min_credit": daily_min_credit,
        "daily_remaining": daily_remaining,
        "daily_pct": daily_pct,
        "practiced_today": daily_done > 0,
        "day_credited": day_credited,
        "daily_completed": daily_done >= daily_target,
        "hours_done": hours_done,
        "hours_target": hours_target,
        "hours_left": hours_left,
        "hours_pct": hours_pct,
        "words_done": words_done,
        "words_mastered": vocab_mastered,
        "words_target": words_target,
        "words_left": words_left,
        "words_pct": words_pct,
        "idioms_done": idioms_done,
        "idioms_total": idioms_total,
        "idioms_left": idioms_left,
        "idioms_pct": idioms_pct,
        "collocations_done": collocations_done,
        "collocations_total": collocations_total,
        "collocations_left": collocations_left,
        "collocations_pct": collocations_pct,
        "topics_done": topics_done,
        "topics_target": topics_target,
        "topics_left": topics_left,
        "topics_pct": topics_pct,
        "units_done": units_done,
        "units_total": units_total,
        "units_left": units_left,
        "units_pct": units_pct,
        "parts_progress": parts_progress,
        "next_unit": next_unit,
        "drills_done": drills_done,
        "drills_target": drills_target,
        "drills_left": drills_left,
        "drills_pct": drills_pct,
        "overall_pct": overall_pct,
    }

    return {
        "language": lang,
        "settings": safe_settings,
        "streak": streak,
        "today": today_activity,
        "weekly": weekly,
        "goal_progress": goal_progress,
        "stats": {
            "vocab_total": vocab_total,
            "vocab_due": vocab_due,
            "vocab_mastered": vocab_mastered,
            "vocab_studied": vocab_studied,
            "srs_warmup_due": srs_warmup_due,
            "studied_total": studied_total,
            "active_errors": active_errors,
            "resolved_errors": resolved_errors,
            "writing_count": writing_count,
            "accuracy": accuracy,
            "total_attempts": total_attempts,
            "total_minutes": total_minutes,
            "total_drills": total_drills,
            "total_words_reviewed": total_words_reviewed,
        },
        "topics": topics_out,
        "weak_spots": weak_spots,
        "scenarios": [s for s in SCENARIOS if s["language_code"] == lang],
    }


def build_widget_payload(lang: str, db_path: str = db.DB_PATH) -> Dict[str, Any]:
    boot = build_bootstrap(lang, db_path)
    g = boot["goal_progress"]
    last_active = db.get_last_active_date(lang, db_path)
    return {
        "brand": boot["settings"].get("brand_name", "Pavlingo"),
        "user_name": boot["settings"].get("user_name", "Павел") or "Павел",
        "language": lang,
        "date": date.today().isoformat(),
        "last_active_date": last_active,
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "streak": boot["streak"],
        "practiced_today": g["practiced_today"],
        "day_credited": g["day_credited"],
        "daily_min_credit": g["daily_min_credit"],
        "daily_completed": g["daily_completed"],
        "daily_done": g["daily_done"],
        "daily_target": g["daily_target"],
        "daily_remaining": g["daily_remaining"],
        "daily_pct": g["daily_pct"],
        "today_xp": boot["today"].get("xp", 0),
        "today_words": boot["today"].get("words_reviewed", 0),
        "today_drills": boot["today"].get("drills_completed", 0),
        "goal_title": g["title"],
        "goal_deadline": g["deadline"],
        "days_to_deadline": g["days_to_deadline"],
        "overall_pct": g["overall_pct"],
        "hours_done": g["hours_done"],
        "hours_target": g["hours_target"],
        "hours_left": g["hours_left"],
        "words_done": g["words_done"],
        "words_target": g["words_target"],
        "words_left": g["words_left"],
        "topics_done": g["topics_done"],
        "topics_target": g["topics_target"],
        "topics_left": g["topics_left"],
        "drills_done": g["drills_done"],
        "drills_target": g["drills_target"],
        "drills_left": g["drills_left"],
    }


def build_daily_quest(lang: str, count: int = 30, db_path: str = db.DB_PATH) -> Dict[str, Any]:
    import random

    count = max(5, min(60, int(count or 30)))
    conn = db.get_connection(db_path)
    today_str = date.today().isoformat()

    # 1) Active errors for rehab (up to ~15% of quest)
    err_limit = min(4, max(1, count // 7))
    err_rows = conn.execute(
        """
        SELECT * FROM error_journal
        WHERE language_code = ? AND status = 'active'
        ORDER BY mistake_count DESC, updated_at DESC
        LIMIT ?
        """,
        (lang, err_limit),
    ).fetchall()
    err_tasks = []
    for er in err_rows:
        orig = None
        if er["exercise_id"]:
            orig = conn.execute("SELECT * FROM exercises WHERE id = ?", (er["exercise_id"],)).fetchone()
        if not orig and er["prompt_ru"]:
            orig = conn.execute(
                "SELECT * FROM exercises WHERE language_code = ? AND lower(prompt_ru) = lower(?) LIMIT 1",
                (lang, er["prompt_ru"].strip()),
            ).fetchone()
        full_target = orig["target_text"] if orig else er["correct_answer"]
        alts = json.loads(orig["alternatives_json"] or "[]") if orig else []
        native_var = (orig["native_variant"] or full_target) if orig else full_target
        err_tasks.append({
            "task_type": "weak_spot",
            "id": (orig["id"] if orig else er["exercise_id"]) or f"err_{er['id']}",
            "error_id": er["id"],
            "topic_id": "weak_spots",
            "topic_title": f"Работа над ошибками • {er['category']}",
            "language_code": er["language_code"],
            "prompt_ru": er["prompt_ru"] or (orig["prompt_ru"] if orig else f"Исправьте фразу (было: «{er['user_answer']}»)"),
            "target_text": full_target,
            "alternatives": alts,
            "native_variant": native_var,
            "hint": f"Категория: {er['category']} • Реабилитация: {er['rehab_streak']}/3",
            "explanation_ru": er["explanation_ru"] or (orig["explanation_ru"] if orig else f"Ошибок ранее: {er['mistake_count']}"),
            "error_category": er["category"],
            "cloze_sentence": orig["cloze_sentence"] if orig else "",
            "cloze_answer": orig["cloze_answer"] if orig else "",
        })

    # 2) Vocabulary cards for 4-choice SRS quiz (~30% of quest)
    vocab_target = max(3, round(count * 0.30))
    all_vocab = [dict(r) for r in conn.execute(
        """
        SELECT * FROM vocabulary
        WHERE language_code = ?
        ORDER BY
          CASE WHEN repetitions > 0 AND next_review_date <= ? THEN 0
               WHEN repetitions = 0 AND last_reviewed_at IS NULL THEN 1
               ELSE 2 END,
          next_review_date ASC, RANDOM()
        """,
        (lang, today_str),
    ).fetchall()]

    vocab_tasks = []
    if len(all_vocab) >= 4:
        chosen_vocab = all_vocab[:vocab_target]
        for idx_v, v in enumerate(chosen_vocab):
            distractor_pool = [x for x in all_vocab if x["id"] != v["id"] and x["translation_ru"].lower() != v["translation_ru"].lower()]
            random.shuffle(distractor_pool)
            distractors = distractor_pool[:3]
            # Alternate direction: EN->RU (pick translation) and RU->EN (pick term)
            direction = "en_to_ru" if idx_v % 2 == 0 else "ru_to_en"
            if direction == "en_to_ru":
                options = [{"label": v["translation_ru"], "is_correct": True}] + [
                    {"label": d["translation_ru"], "is_correct": False} for d in distractors
                ]
            else:
                options = [{"label": v["term"], "is_correct": True}] + [
                    {"label": d["term"], "is_correct": False} for d in distractors
                ]
            random.shuffle(options)
            vocab_tasks.append({
                "task_type": "vocab_choice",
                "direction": direction,
                "vocab_id": v["id"],
                "id": f"vq_{v['id']}",
                "language_code": lang,
                "term": v["term"],
                "translation_ru": v["translation_ru"],
                "ipa": v.get("ipa", ""),
                "topic_tag": v.get("topic_tag", "Словарь"),
                "example_target": v.get("example_target", ""),
                "example_ru": v.get("example_ru", ""),
                "options": options,
            })

    # 3) Remaining slots: exercises split across cloze, builder, dictation, typing
    ex_needed = max(1, count - len(err_tasks) - len(vocab_tasks))
    ex_rows = conn.execute(
        """
        SELECT e.*, t.title AS topic_title, t.level AS topic_level, COALESCE(p.correct_count, 0) AS cc
        FROM exercises e
        JOIN topics t ON t.id = e.topic_id
        LEFT JOIN exercise_progress p ON p.exercise_id = e.id
        WHERE e.language_code = ?
        ORDER BY cc ASC, RANDOM()
        LIMIT ?
        """,
        (lang, ex_needed * 2),
    ).fetchall()
    conn.close()

    ex_pool = []
    for r in ex_rows:
        ed = dict(r)
        ed["alternatives"] = json.loads(ed.pop("alternatives_json", "[]") or "[]")
        ex_pool.append(ed)
    if not ex_pool:
        ex_pool = []

    modes_cycle = ["cloze", "builder", "typing", "dictation", "cloze", "typing", "builder"]
    ex_tasks = []
    for i in range(ex_needed):
        if not ex_pool:
            break
        base = dict(ex_pool[i % len(ex_pool)])
        base["task_type"] = modes_cycle[i % len(modes_cycle)]
        ex_tasks.append(base)

    # Interleave buckets for a Duolingo-style varied rhythm
    buckets = [vocab_tasks, [t for t in ex_tasks if t["task_type"] == "cloze"],
               [t for t in ex_tasks if t["task_type"] == "builder"],
               [t for t in ex_tasks if t["task_type"] == "typing"],
               [t for t in ex_tasks if t["task_type"] == "dictation"],
               err_tasks]
    interleaved = []
    while len(interleaved) < count and any(buckets):
        for b in buckets:
            if b and len(interleaved) < count:
                interleaved.append(b.pop(0))

    breakdown = {}
    for t in interleaved:
        breakdown[t["task_type"]] = breakdown.get(t["task_type"], 0) + 1

    return {"items": interleaved, "count": len(interleaved), "breakdown": breakdown}


class AppRequestHandler(BaseHTTPRequestHandler):
    db_path = db.DB_PATH

    def log_message(self, format: str, *args: Any) -> None:
        # Concise server logs
        if args and str(args[0]).startswith(("GET /api", "POST /api", "DELETE /api")):
            sys.stdout.write(f"[API] {args[0]} -> {args[1]}\n")

    def _send_json(self, data: Any, status: int = 200) -> None:
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def _read_json_body(self) -> Dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw) if raw.strip() else {}

    def _serve_static(self, rel_path: str) -> None:
        if rel_path in ("", "/"):
            rel_path = "index.html"
        rel_path = rel_path.lstrip("/")
        full_path = os.path.normpath(os.path.join(STATIC_DIR, rel_path))
        if not full_path.startswith(STATIC_DIR) or not os.path.isfile(full_path):
            # SPA fallback to index.html for clean routes
            full_path = os.path.join(STATIC_DIR, "index.html")
            if not os.path.isfile(full_path):
                self.send_error(404, "Not found")
                return

        mime, _ = mimetypes.guess_type(full_path)
        if full_path.endswith(".json"):
            mime = "application/manifest+json" if "manifest" in full_path else "application/json"
        with open(full_path, "rb") as f:
            content = f.read()

        self.send_response(200)
        self.send_header("Content-Type", f"{mime or 'application/octet-stream'}; charset=utf-8" if (mime or "").startswith(("text/", "application/")) else (mime or "application/octet-stream"))
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(content)

    # ---- GET ----
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)
        lang = (qs.get("lang") or [db.get_settings(self.db_path).get("active_language", "en")])[0]

        try:
            if path == "/api/health":
                return self._send_json({"ok": True, "lan_ip": get_lan_ip()})

            if path == "/api/bootstrap":
                return self._send_json(build_bootstrap(lang, self.db_path))

            if path == "/api/widget":
                return self._send_json(build_widget_payload(lang, self.db_path))

            if path == "/api/daily/quest":
                count = int((qs.get("count") or ["30"])[0])
                return self._send_json(build_daily_quest(lang, count, self.db_path))

            if path == "/api/settings":
                s = db.get_settings(self.db_path)
                s["has_gemini_key"] = bool(s.get("gemini_api_key", "").strip())
                s["has_openai_key"] = bool(s.get("openai_api_key", "").strip())
                s["has_gist_token"] = bool(s.get("widget_gist_token", "").strip())
                return self._send_json(s)

            if path == "/api/topics":
                data = build_bootstrap(lang, self.db_path)
                track = (qs.get("track") or ["all"])[0]
                topics = data["topics"]
                if track != "all":
                    topics = [t for t in topics if t["track"] == track]
                return self._send_json({"topics": topics})

            m = re.match(r"^/api/topics/([^/]+)$", path)
            if m:
                topic_id = m.group(1)
                conn = db.get_connection(self.db_path)
                t = conn.execute("SELECT * FROM topics WHERE id = ?", (topic_id,)).fetchone()
                if not t:
                    conn.close()
                    return self._send_json({"error": "Topic not found"}, 404)
                td = dict(t)
                td["key_patterns"] = json.loads(td.pop("key_patterns_json", "[]") or "[]")
                ex_rows = conn.execute(
                    """
                    SELECT e.*, COALESCE(p.attempts, 0) AS attempts, COALESCE(p.correct_count, 0) AS correct_count
                    FROM exercises e
                    LEFT JOIN exercise_progress p ON p.exercise_id = e.id
                    WHERE e.topic_id = ?
                    ORDER BY e.id ASC
                    """,
                    (topic_id,),
                ).fetchall()
                latest_w_row = conn.execute(
                    """
                    SELECT * FROM writing_submissions
                    WHERE task_id = ?
                    ORDER BY id DESC LIMIT 1
                    """,
                    (f"tb_write_{topic_id}",),
                ).fetchone()
                ch_obj = TEXTBOOK_CHAPTERS.get(td["id"])
                v_terms = (ch_obj or {}).get("vocab_terms") or []
                lang_vocab_rows = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT * FROM vocabulary WHERE language_code = ?",
                        (td["language_code"],),
                    ).fetchall()
                ]
                conn.close()
                exercises = []
                for r in ex_rows:
                    ed = dict(r)
                    ed["alternatives"] = json.loads(ed.pop("alternatives_json", "[]") or "[]")
                    exercises.append(ed)
                td["exercises"] = exercises
                td["chapter"] = ch_obj
                vocab_by_low = {(v.get("term") or "").strip().lower(): v for v in lang_vocab_rows}
                unit_vocab = []
                if v_terms:
                    for vt in v_terms:
                        hit = vocab_by_low.get(vt.strip().lower())
                        if hit:
                            unit_vocab.append(hit)
                else:
                    # Custom PDF or unmapped topic: match by topic_tag == title
                    unit_vocab = [
                        v for v in lang_vocab_rows
                        if (v.get("topic_tag") or "").strip().lower() == (td.get("title") or "").strip().lower()
                    ][:16]
                td["unit_vocab"] = unit_vocab
                if latest_w_row:
                    lw = dict(latest_w_row)
                    lw["rubric"] = json.loads(lw.pop("rubric_json", "{}") or "{}")
                    lw["feedback"] = json.loads(lw.pop("feedback_json", "{}") or "{}")
                    td["latest_writing"] = lw
                else:
                    td["latest_writing"] = None
                return self._send_json(td)

            if path == "/api/practice/queue":
                mode = (qs.get("mode") or ["topic"])[0]
                practice_mode = (qs.get("practice_mode") or [""])[0].strip().lower()
                topic_id = (qs.get("topic_id") or [""])[0]
                limit = int((qs.get("limit") or ["10"])[0])
                exclude_ids = {x for x in (qs.get("exclude") or [""])[0].split(",") if x}
                conn = db.get_connection(self.db_path)

                def _select_mode_partition(rows_list: List[Any], pmode: str, is_topic_scope: bool) -> List[Any]:
                    if not rows_list or not pmode:
                        return rows_list
                    stable = sorted(rows_list, key=lambda r: str(r["id"]))
                    if is_topic_scope:
                        slot_map = {"cloze": 0, "builder": 1, "typing": 2, "dictation": 3}
                        if pmode in slot_map and len(stable) >= 4:
                            slot = slot_map[pmode]
                            bucket = [r for i, r in enumerate(stable) if i % 4 == slot]
                            if bucket:
                                return bucket
                    else:
                        slot_map = {"cloze": 0, "builder": 1, "typing": 2, "dictation": 3, "speaking": 4}
                        if pmode in slot_map and len(stable) >= 5:
                            slot = slot_map[pmode]
                            bucket = [r for i, r in enumerate(stable) if i % 5 == slot]
                            if bucket:
                                return bucket
                    return rows_list

                already_done = 0
                bucket_total = 0

                def _order_and_pick(rows_list: List[Any], is_topic_scope: bool) -> List[Dict[str, Any]]:
                    nonlocal already_done, bucket_total
                    partitioned = _select_mode_partition(rows_list, practice_mode, is_topic_scope)
                    bucket_total = len(partitioned)
                    if is_topic_scope:
                        unfinished = [r for r in partitioned if int(r["cc"] or 0) == 0]
                        done_cnt = len(partitioned) - len(unfinished)
                        if unfinished:
                            already_done = done_cnt
                            shuffled = list(unfinished)
                            random.shuffle(shuffled)
                            fresh = [r for r in shuffled if r["id"] not in exclude_ids]
                            chosen = (fresh if fresh else shuffled)[:limit]
                        else:
                            # All exercises in this bucket already completed -> full refresher round
                            already_done = 0
                            shuffled = list(partitioned)
                            random.shuffle(shuffled)
                            fresh = [r for r in shuffled if r["id"] not in exclude_ids]
                            chosen = (fresh if fresh else shuffled)[:limit]
                    else:
                        # Sort by mastery ascending, randomized within the same mastery tier
                        shuffled = list(partitioned)
                        random.shuffle(shuffled)
                        shuffled.sort(key=lambda r: int(r["cc"] or 0))
                        fresh = [r for r in shuffled if r["id"] not in exclude_ids]
                        chosen = (fresh if fresh else shuffled)[:limit]
                    out: List[Dict[str, Any]] = []
                    for r in chosen:
                        ed = dict(r)
                        ed["alternatives"] = json.loads(ed.pop("alternatives_json", "[]") or "[]")
                        out.append(ed)
                    return out

                items: List[Dict[str, Any]] = []
                if mode == "weak_spots":
                    err_rows = conn.execute(
                        """
                        SELECT * FROM error_journal
                        WHERE language_code = ? AND status = 'active'
                        ORDER BY mistake_count DESC, updated_at DESC
                        LIMIT ?
                        """,
                        (lang, limit),
                    ).fetchall()
                    for er in err_rows:
                        items.append({
                            "id": er["exercise_id"] or f"err_{er['id']}",
                            "error_id": er["id"],
                            "topic_id": "weak_spots",
                            "topic_title": f"Работа над ошибками • {er['category']}",
                            "language_code": er["language_code"],
                            "prompt_ru": er["prompt_ru"] or f"Исправьте фразу (было: «{er['user_answer']}»)",
                            "target_text": er["correct_answer"],
                            "alternatives": [],
                            "native_variant": er["correct_answer"],
                            "hint": f"Категория: {er['category']} • Прогресс реабилитации: {er['rehab_streak']}/3",
                            "explanation_ru": er["explanation_ru"] or f"Вы допустили эту ошибку {er['mistake_count']} раз(а).",
                            "error_category": er["category"],
                            "cloze_sentence": "",
                            "cloze_answer": "",
                            "difficulty": "Review",
                        })
                elif topic_id:
                    rows = conn.execute(
                        """
                        SELECT e.*, t.title AS topic_title, t.level AS topic_level, COALESCE(p.correct_count, 0) AS cc
                        FROM exercises e
                        JOIN topics t ON t.id = e.topic_id
                        LEFT JOIN exercise_progress p ON p.exercise_id = e.id
                        WHERE e.topic_id = ?
                        ORDER BY e.id ASC
                        """,
                        (topic_id,),
                    ).fetchall()
                    items = _order_and_pick(rows, True)
                elif mode == "jku":
                    rows = conn.execute(
                        """
                        SELECT e.*, t.title AS topic_title, t.level AS topic_level, COALESCE(p.correct_count, 0) AS cc
                        FROM exercises e
                        JOIN topics t ON t.id = e.topic_id
                        LEFT JOIN exercise_progress p ON p.exercise_id = e.id
                        WHERE e.language_code = ? AND t.track = 'jku_ai'
                        ORDER BY e.id ASC
                        """,
                        (lang,),
                    ).fetchall()
                    items = _order_and_pick(rows, False)
                else:
                    rows = conn.execute(
                        """
                        SELECT e.*, t.title AS topic_title, t.level AS topic_level, COALESCE(p.correct_count, 0) AS cc
                        FROM exercises e
                        JOIN topics t ON t.id = e.topic_id
                        LEFT JOIN exercise_progress p ON p.exercise_id = e.id
                        WHERE e.language_code = ?
                        ORDER BY e.id ASC
                        """,
                        (lang,),
                    ).fetchall()
                    items = _order_and_pick(rows, False)

                conn.close()
                return self._send_json({
                    "items": items,
                    "count": len(items),
                    "already_done": already_done,
                    "bucket_total": bucket_total or len(items),
                })

            if path == "/api/srs/warmup":
                limit = max(1, min(20, int((qs.get("limit") or ["7"])[0])))
                include_recent = (qs.get("include_recent") or ["0"])[0] in ("1", "true", "yes")
                today_str = date.today().isoformat()
                conn = db.get_connection(self.db_path)

                all_v = [dict(r) for r in conn.execute("SELECT * FROM vocabulary WHERE language_code = ?", (lang,)).fetchall()]
                all_e = [
                    dict(r)
                    for r in conn.execute(
                        """
                        SELECT e.*, t.title AS topic_title,
                               COALESCE(p.correct_count, 0) AS correct_count,
                               COALESCE(p.srs_reps, 0) AS srs_reps,
                               COALESCE(p.srs_interval, 0) AS srs_interval,
                               COALESCE(p.srs_next_date, '') AS srs_next_date,
                               COALESCE(p.last_practiced_at, '') AS last_practiced_at
                        FROM exercises e
                        JOIN topics t ON t.id = e.topic_id
                        LEFT JOIN exercise_progress p ON p.exercise_id = e.id
                        WHERE e.language_code = ?
                        """,
                        (lang,),
                    ).fetchall()
                ]
                conn.close()

                due_v = [v for v in all_v if (v["repetitions"] > 0 and v["next_review_date"] <= today_str) or (v["repetitions"] == 0 and v["last_reviewed_at"])]
                due_e = [e for e in all_e if e["correct_count"] > 0 and e["srs_next_date"] and e["srs_next_date"] <= today_str]
                due_count = len(due_v) + len(due_e)

                studied_v = [v for v in all_v if v["repetitions"] > 0 or v["last_reviewed_at"]]
                studied_e = [e for e in all_e if e["correct_count"] > 0]
                studied_total = len(studied_v) + len(studied_e)

                chosen_v = list(due_v)
                chosen_e = list(due_e)
                if include_recent and (len(chosen_v) + len(chosen_e)) < limit:
                    due_v_ids = {v["id"] for v in chosen_v}
                    due_e_ids = {e["id"] for e in chosen_e}
                    extra_v = [v for v in studied_v if v["id"] not in due_v_ids]
                    extra_e = [e for e in studied_e if e["id"] not in due_e_ids]
                    random.shuffle(extra_v)
                    random.shuffle(extra_e)
                    chosen_v.extend(extra_v)
                    chosen_e.extend(extra_e)

                items = []
                for v in chosen_v:
                    distrs = [x["translation_ru"] for x in all_v if x["id"] != v["id"] and x["translation_ru"] != v["translation_ru"]]
                    random.shuffle(distrs)
                    opts = [{"label": v["translation_ru"], "is_correct": True}] + [{"label": d, "is_correct": False} for d in distrs[:3]]
                    random.shuffle(opts)
                    items.append({
                        "kind": "vocab",
                        "id": v["id"],
                        "language_code": lang,
                        "front": v["term"],
                        "back": v["translation_ru"],
                        "example_en": v.get("example_target", ""),
                        "example_ru": v.get("example_ru", ""),
                        "tag": v.get("topic_tag", "Словарь"),
                        "level": v.get("level", "B1"),
                        "interval_days": int(v.get("interval_days") or 0),
                        "repetitions": int(v.get("repetitions") or 0),
                        "options": opts,
                    })

                for e in chosen_e:
                    distrs = [x["prompt_ru"] for x in all_e if x["id"] != e["id"] and x["prompt_ru"] != e["prompt_ru"]]
                    random.shuffle(distrs)
                    opts = [{"label": e["prompt_ru"], "is_correct": True}] + [{"label": d, "is_correct": False} for d in distrs[:3]]
                    random.shuffle(opts)
                    items.append({
                        "kind": "exercise",
                        "id": e["id"],
                        "language_code": lang,
                        "front": e["target_text"],
                        "back": e["prompt_ru"],
                        "example_en": e.get("explanation_ru") or e.get("hint") or "",
                        "example_ru": "",
                        "tag": e.get("topic_title", "Учебник"),
                        "level": e.get("difficulty", "B1"),
                        "interval_days": int(e.get("srs_interval") or 0),
                        "repetitions": int(e.get("srs_reps") or 0),
                        "options": opts,
                    })

                random.shuffle(items)
                return self._send_json({
                    "items": items[:limit],
                    "due_count": due_count,
                    "studied_total": studied_total,
                })

            if path == "/api/vocab":
                flt = (qs.get("filter") or ["all"])[0]
                tag = (qs.get("tag") or [""])[0]
                search_q = (qs.get("q") or [""])[0].strip().lower()
                today_str = date.today().isoformat()
                settings = db.get_settings(self.db_path)
                new_limit = max(1, int(settings.get("daily_new_words_limit", "50") or 50))
                conn = db.get_connection(self.db_path)

                introduced_today = conn.execute(
                    "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND repetitions <= 1 AND last_reviewed_at LIKE ?",
                    (lang, f"{today_str}%"),
                ).fetchone()[0]
                new_quota_left = max(0, new_limit - introduced_today)

                if flt == "due":
                    tag_sql = " AND topic_tag = ?" if tag else ""
                    tag_p = [tag] if tag else []
                    rev_rows = [
                        dict(r)
                        for r in conn.execute(
                            f"SELECT * FROM vocabulary WHERE language_code = ? AND ((repetitions > 0 AND next_review_date <= ?) OR (repetitions = 0 AND last_reviewed_at IS NOT NULL)){tag_sql} ORDER BY next_review_date ASC, id ASC",
                            [lang, today_str] + tag_p,
                        ).fetchall()
                    ]
                    new_rows = [
                        dict(r)
                        for r in conn.execute(
                            f"SELECT * FROM vocabulary WHERE language_code = ? AND repetitions = 0 AND last_reviewed_at IS NULL{tag_sql} ORDER BY id ASC LIMIT ?",
                            [lang] + tag_p + [new_quota_left],
                        ).fetchall()
                    ] if new_quota_left > 0 else []
                    rows = rev_rows + new_rows
                else:
                    sql = "SELECT * FROM vocabulary WHERE language_code = ?"
                    params: List[Any] = [lang]
                    if flt == "mastered":
                        sql += " AND repetitions >= 2"
                    if tag:
                        sql += " AND topic_tag = ?"
                        params.append(tag)
                    sql += " ORDER BY next_review_date ASC, id DESC"
                    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]

                if search_q:
                    rows = [
                        r for r in rows
                        if search_q in r["term"].lower() or search_q in r["translation_ru"].lower() or search_q in r["topic_tag"].lower()
                    ]

                tags = [
                    {"tag": r["topic_tag"], "count": r["cnt"]}
                    for r in conn.execute(
                        "SELECT topic_tag, COUNT(*) AS cnt FROM vocabulary WHERE language_code = ? GROUP BY topic_tag ORDER BY cnt DESC",
                        (lang,),
                    ).fetchall()
                ]
                due_rev_cnt = conn.execute(
                    "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND ((repetitions > 0 AND next_review_date <= ?) OR (repetitions = 0 AND last_reviewed_at IS NOT NULL))",
                    (lang, today_str),
                ).fetchone()[0]
                unseen_cnt = conn.execute(
                    "SELECT COUNT(*) FROM vocabulary WHERE language_code = ? AND repetitions = 0 AND last_reviewed_at IS NULL",
                    (lang,),
                ).fetchone()[0]
                due_count = due_rev_cnt + min(unseen_cnt, new_quota_left)
                conn.close()
                return self._send_json({"items": rows, "tags": tags, "due_count": due_count, "daily_new_limit": new_limit})

            if path == "/api/errors":
                status_flt = (qs.get("status") or ["active"])[0]
                conn = db.get_connection(self.db_path)
                if status_flt == "all":
                    rows = conn.execute(
                        "SELECT * FROM error_journal WHERE language_code = ? ORDER BY status ASC, mistake_count DESC, updated_at DESC",
                        (lang,),
                    ).fetchall()
                else:
                    rows = conn.execute(
                        "SELECT * FROM error_journal WHERE language_code = ? AND status = ? ORDER BY mistake_count DESC, updated_at DESC",
                        (lang, status_flt),
                    ).fetchall()

                breakdown = []
                for r in conn.execute(
                    """
                    SELECT category, SUM(mistake_count) AS total, COUNT(*) AS items, MAX(correct_answer) AS sample_target, MAX(exercise_id) AS sample_ex_id
                    FROM error_journal
                    WHERE language_code = ? AND status = 'active'
                    GROUP BY category
                    ORDER BY total DESC
                    """,
                    (lang,),
                ).fetchall():
                    sample_tid = ""
                    if r["sample_ex_id"]:
                        erow = conn.execute("SELECT topic_id FROM exercises WHERE id = ?", (r["sample_ex_id"],)).fetchone()
                        if erow:
                            sample_tid = erow["topic_id"]
                    breakdown.append({
                        "category": r["category"],
                        "count": r["total"],
                        "items": r["items"],
                        "remediation": evaluator.suggest_remediation(
                            r["category"], target_text=r["sample_target"] or "", topic_id=sample_tid, language_code=lang
                        ),
                    })
                conn.close()
                return self._send_json({"items": [dict(r) for r in rows], "breakdown": breakdown})

            if path == "/api/chat/scenarios":
                return self._send_json({"scenarios": [s for s in SCENARIOS if s["language_code"] == lang]})

            if path == "/api/chat/sessions":
                conn = db.get_connection(self.db_path)
                rows = conn.execute(
                    "SELECT * FROM chat_sessions WHERE language_code = ? ORDER BY id DESC LIMIT 20",
                    (lang,),
                ).fetchall()
                conn.close()
                return self._send_json({"sessions": [dict(r) for r in rows]})

            m = re.match(r"^/api/chat/sessions/(\d+)$", path)
            if m:
                sid = int(m.group(1))
                conn = db.get_connection(self.db_path)
                sess = conn.execute("SELECT * FROM chat_sessions WHERE id = ?", (sid,)).fetchone()
                if not sess:
                    conn.close()
                    return self._send_json({"error": "Session not found"}, 404)
                msgs = []
                for r in conn.execute("SELECT * FROM chat_messages WHERE session_id = ? ORDER BY id ASC", (sid,)).fetchall():
                    md = dict(r)
                    md["feedback"] = json.loads(md.pop("feedback_json", "{}") or "{}")
                    msgs.append(md)
                conn.close()
                return self._send_json({"session": dict(sess), "messages": msgs})

            if path == "/api/writing/tasks":
                tasks = [t for t in WRITING_TASKS if t["language_code"] == lang]
                conn = db.get_connection(self.db_path)
                subs = []
                for r in conn.execute(
                    "SELECT * FROM writing_submissions WHERE language_code = ? ORDER BY id DESC LIMIT 30",
                    (lang,),
                ).fetchall():
                    sd = dict(r)
                    sd["rubric"] = json.loads(sd.pop("rubric_json", "{}") or "{}")
                    sd["feedback"] = json.loads(sd.pop("feedback_json", "{}") or "{}")
                    subs.append(sd)
                conn.close()
                # Track best score per task
                best_by_task: Dict[str, int] = {}
                for s in subs:
                    tid = s["task_id"]
                    best_by_task[tid] = max(best_by_task.get(tid, 0), int(s["overall_score"] or 0))
                enriched = [{**t, "best_score": best_by_task.get(t["id"], 0)} for t in tasks]
                return self._send_json({
                    "tasks": enriched,
                    "phrasebank": ACADEMIC_PHRASEBANK.get(lang, ACADEMIC_PHRASEBANK["en"]),
                    "submissions": subs,
                })

            if path == "/api/export":
                return self._send_json(db.export_all_data(self.db_path))

            # Static files / PWA
            return self._serve_static(path)

        except Exception as exc:
            return self._send_json({"error": str(exc)}, 500)

    # ---- POST ----
    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self._read_json_body()

            if path == "/api/settings":
                updated = db.update_settings(body, self.db_path)
                updated["has_gemini_key"] = bool(updated.get("gemini_api_key", "").strip())
                updated["has_openai_key"] = bool(updated.get("openai_api_key", "").strip())
                return self._send_json(updated)

            if path == "/api/ai/test":
                settings = db.get_settings(self.db_path)
                # Allow testing unsaved settings passed in body
                for k in ("ai_provider", "gemini_api_key", "gemini_model", "openai_api_key", "openai_model", "ollama_url", "ollama_model"):
                    if k in body and body[k] is not None:
                        settings[k] = str(body[k])
                result = ai_service.test_ai_connection(settings)
                return self._send_json(result)

            if path == "/api/practice/generate":
                lang = body.get("language_code", "en")
                topic_id = body.get("topic_id", "")
                topic_title = body.get("topic_title", "Academic English & AI")
                level = body.get("level", "B2")
                count = int(body.get("count") or 5)
                exclude_ids = set(body.get("exclude_ids") or [])

                conn = db.get_connection(self.db_path)
                existing_targets = []
                if topic_id:
                    t_row = conn.execute("SELECT title, level FROM topics WHERE id = ?", (topic_id,)).fetchone()
                    if t_row:
                        topic_title = t_row["title"]
                        level = t_row["level"]
                    existing_targets = [
                        r["target_text"]
                        for r in conn.execute("SELECT target_text FROM exercises WHERE topic_id = ?", (topic_id,)).fetchall()
                    ]

                settings = db.get_settings(self.db_path)
                gen = ai_service.generate_more_exercises(
                    settings, lang, topic_title, level, existing_targets=existing_targets, count=count
                )
                created_items = []
                if gen.get("ok") and gen.get("exercises"):
                    save_topic_id = topic_id if topic_id else ("jku_ai_ml" if lang == "en" else "de_a1_start")
                    for idx, ex in enumerate(gen["exercises"]):
                        if not ex.get("target_text"):
                            continue
                        ex_id = f"ai_{uuid.uuid4().hex[:8]}_{idx}"
                        conn.execute(
                            """
                            INSERT INTO exercises
                            (id, topic_id, language_code, prompt_ru, target_text, alternatives_json, native_variant, hint, explanation_ru, error_category, cloze_sentence, cloze_answer, difficulty, is_custom)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
                            """,
                            (
                                ex_id, save_topic_id, lang,
                                ex.get("prompt_ru", "Переведите фразу"),
                                ex["target_text"].strip(),
                                json.dumps(ex.get("alternatives", []), ensure_ascii=False),
                                ex.get("native_variant", ex["target_text"]),
                                ex.get("hint", ""),
                                ex.get("explanation_ru", ""),
                                ex.get("error_category", "Конструкции"),
                                ex.get("cloze_sentence", ""),
                                ex.get("cloze_answer", ""),
                                level,
                            ),
                        )
                        created_items.append({
                            "id": ex_id, "topic_id": save_topic_id, "topic_title": f"✦ {topic_title}",
                            "language_code": lang, **ex,
                        })
                    conn.commit()
                    conn.close()
                    return self._send_json({"items": created_items, "source": "ai", "count": len(created_items)}, 201)

                # Offline fallback: pull fresh unseen exercises from DB
                rows = conn.execute(
                    """
                    SELECT e.*, t.title AS topic_title, COALESCE(p.correct_count, 0) AS cc
                    FROM exercises e
                    JOIN topics t ON t.id = e.topic_id
                    LEFT JOIN exercise_progress p ON p.exercise_id = e.id
                    WHERE e.language_code = ?
                    ORDER BY cc ASC, RANDOM()
                    """,
                    (lang,),
                ).fetchall()
                conn.close()
                pool = [r for r in rows if r["id"] not in exclude_ids] or rows
                out = []
                for r in pool[:count]:
                    ed = dict(r)
                    ed["alternatives"] = json.loads(ed.pop("alternatives_json", "[]") or "[]")
                    out.append(ed)
                return self._send_json({"items": out, "source": "database", "count": len(out)})

            if path == "/api/practice/check":
                user_answer = body.get("user_answer", "")
                target_text = body.get("target_text", "")
                alternatives = body.get("alternatives", [])
                lang = body.get("language_code", "en")
                mode = body.get("mode", "typing")
                exercise_id = body.get("exercise_id", "")
                error_id = body.get("error_id")
                prompt_ru = body.get("prompt_ru", "")
                default_cat = body.get("error_category", "Грамматика")
                explanation_ru = body.get("explanation_ru", "")
                use_ai_check = bool(body.get("use_ai_check", False))

                res = evaluator.evaluate_answer(
                    user_answer=user_answer,
                    target_text=target_text,
                    alternatives=alternatives,
                    language_code=lang,
                    default_category=default_cat,
                    mode=mode,
                )

                # Optional AI second opinion for valid paraphrases
                if not res["is_correct"] and use_ai_check and user_answer.strip():
                    settings = db.get_settings(self.db_path)
                    ai_eval = ai_service.ai_evaluate_free_translation(settings, lang, prompt_ru, target_text, user_answer)
                    if ai_eval:
                        res["ai_feedback"] = ai_eval
                        if ai_eval.get("is_correct"):
                            res["is_correct"] = True
                            res["status"] = "correct"
                            res["score"] = max(res["score"], float(ai_eval.get("score", 92)))
                            res["feedback_short"] = "AI подтвердил: ваш вариант грамматически верен и передаёт смысл!"
                        if ai_eval.get("explanation_ru"):
                            explanation_ru = ai_eval["explanation_ru"]

                # Persist progress & errors
                conn = db.get_connection(self.db_path)
                now_iso = datetime.now(timezone.utc).isoformat()
                if exercise_id and not str(exercise_id).startswith("err_"):
                    ex_exists = conn.execute("SELECT 1 FROM exercises WHERE id = ?", (exercise_id,)).fetchone()
                    if ex_exists:
                        tomorrow_str = (date.today() + timedelta(days=1)).isoformat()
                        today_str = date.today().isoformat()
                        next_srs = tomorrow_str if res["is_correct"] else today_str
                        conn.execute(
                            """
                            INSERT INTO exercise_progress (exercise_id, language_code, attempts, correct_count, last_correct, last_practiced_at, srs_reps, srs_interval, srs_next_date)
                            VALUES (?, ?, 1, ?, ?, ?, ?, ?, ?)
                            ON CONFLICT(exercise_id) DO UPDATE SET
                                attempts = attempts + 1,
                                correct_count = correct_count + excluded.correct_count,
                                last_correct = excluded.last_correct,
                                last_practiced_at = excluded.last_practiced_at,
                                srs_reps = CASE WHEN excluded.last_correct = 1 THEN MAX(1, exercise_progress.srs_reps) ELSE 0 END,
                                srs_interval = CASE WHEN excluded.last_correct = 1 THEN MAX(1, exercise_progress.srs_interval) ELSE 0 END,
                                srs_next_date = CASE WHEN excluded.last_correct = 1 AND exercise_progress.srs_next_date > ? THEN exercise_progress.srs_next_date ELSE excluded.srs_next_date END
                            """,
                            (
                                exercise_id,
                                lang,
                                1 if res["is_correct"] else 0,
                                1 if res["is_correct"] else 0,
                                now_iso,
                                1 if res["is_correct"] else 0,
                                1 if res["is_correct"] else 0,
                                next_srs,
                                today_str,
                            ),
                        )
                        conn.commit()
                conn.close()

                logged_error = None
                rehab_result = None
                if not res["is_correct"] and user_answer.strip():
                    full_correct = (body.get("full_target_text") or "").strip() or res["matched_target"]
                    logged_user_ans = (
                        f"Пропуск: «{user_answer.strip()}» вместо «{target_text}»"
                        if mode == "cloze"
                        else user_answer
                    )
                    logged_error = db.log_error(
                        language_code=lang,
                        user_answer=logged_user_ans,
                        correct_answer=full_correct,
                        category=res["inferred_category"],
                        prompt_ru=prompt_ru,
                        explanation_ru=explanation_ru,
                        exercise_id=exercise_id,
                        source=mode,
                        db_path=self.db_path,
                    )
                elif res["is_correct"] and error_id:
                    rehab_result = db.rehabilitate_error(int(error_id), True, db_path=self.db_path)

                db.record_activity(
                    lang,
                    xp=8 if res["is_correct"] else 2,
                    drills=1,
                    speaking=1 if mode in ("speaking", "shadowing") else 0,
                    minutes=0.5,
                    db_path=self.db_path,
                )

                remediation = None
                if not res["is_correct"]:
                    orig_tid = ""
                    if exercise_id and not str(exercise_id).startswith("err_"):
                        c_rem = db.get_connection(self.db_path)
                        r_ex = c_rem.execute("SELECT topic_id FROM exercises WHERE id = ?", (exercise_id,)).fetchone()
                        c_rem.close()
                        if r_ex:
                            orig_tid = r_ex["topic_id"]
                    remediation = evaluator.suggest_remediation(
                        res["inferred_category"],
                        target_text=(body.get("full_target_text") or "").strip() or res["matched_target"],
                        topic_id=orig_tid,
                        language_code=lang,
                    )

                res["logged_error"] = logged_error
                res["rehab_result"] = rehab_result
                res["remediation"] = remediation
                res["explanation_ru"] = explanation_ru
                return self._send_json(res)

            if path == "/api/srs/review-item":
                kind = (body.get("kind") or "vocab").strip().lower()
                item_id = body.get("id")
                quality = int(body.get("quality", 3))
                if kind == "exercise":
                    updated = db.review_exercise_srs(str(item_id), quality, self.db_path)
                else:
                    updated = db.review_vocab_card(int(item_id), quality, self.db_path)
                if not updated:
                    return self._send_json({"error": "Карточка не найдена"}, 404)
                return self._send_json({"ok": True, "item": updated})

            if path == "/api/activity/log":
                lang = body.get("language_code", "en")
                db.record_activity(
                    lang,
                    xp=max(0, int(body.get("xp", 0) or 0)),
                    drills=max(0, int(body.get("drills", 0) or 0)),
                    words=max(0, int(body.get("words", 0) or 0)),
                    speaking=max(0, int(body.get("speaking", 0) or 0)),
                    minutes=max(0.0, float(body.get("minutes", 0) or 0)),
                    db_path=self.db_path,
                )
                boot = build_bootstrap(lang, self.db_path)
                return self._send_json({
                    "ok": True,
                    "streak": boot["streak"],
                    "today": boot["today"],
                    "goal_progress": boot["goal_progress"],
                })

            if path == "/api/vocab":
                lang = body.get("language_code", "en")
                term = (body.get("term") or "").strip()
                translation_ru = (body.get("translation_ru") or "").strip()
                if not term or not translation_ru:
                    return self._send_json({"error": "Заполните слово и перевод"}, 400)
                conn = db.get_connection(self.db_path)
                today_str = date.today().isoformat()
                conn.execute(
                    """
                    INSERT INTO vocabulary
                    (language_code, term, translation_ru, ipa, part_of_speech, gender, plural_form, verb_forms, example_target, example_ru, topic_tag, level, is_custom, next_review_date)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                    ON CONFLICT(language_code, term) DO UPDATE SET
                        translation_ru = excluded.translation_ru,
                        ipa = COALESCE(NULLIF(excluded.ipa, ''), ipa),
                        example_target = COALESCE(NULLIF(excluded.example_target, ''), example_target),
                        example_ru = COALESCE(NULLIF(excluded.example_ru, ''), example_ru),
                        topic_tag = COALESCE(NULLIF(excluded.topic_tag, ''), topic_tag)
                    """,
                    (
                        lang,
                        term,
                        translation_ru,
                        body.get("ipa", ""),
                        body.get("part_of_speech", ""),
                        body.get("gender", ""),
                        body.get("plural_form", ""),
                        body.get("verb_forms", ""),
                        body.get("example_target", ""),
                        body.get("example_ru", ""),
                        body.get("topic_tag", "Мои слова"),
                        body.get("level", "B1"),
                        today_str,
                    ),
                )
                conn.commit()
                item = dict(
                    conn.execute(
                        "SELECT * FROM vocabulary WHERE language_code = ? AND term = ?",
                        (lang, term),
                    ).fetchone()
                )
                conn.close()
                return self._send_json({"item": item}, 201)

            if path == "/api/vocab/generate":
                lang = body.get("language_code", "en")
                topic = (body.get("topic") or "").strip()
                level = body.get("level", "B2")
                count = int(body.get("count") or 15)
                if not topic:
                    return self._send_json({"error": "Введите тему для генерации слов"}, 400)
                settings = db.get_settings(self.db_path)
                gen = ai_service.generate_vocab_pack(settings, lang, topic, level, count)
                if not gen.get("ok"):
                    return self._send_json({"error": gen.get("error", "Подключите Gemini API в Настройках для генерации слов")}, 400)
                conn = db.get_connection(self.db_path)
                today_str = date.today().isoformat()
                added = 0
                for v in gen.get("vocabulary", []):
                    term = (v.get("term") or "").strip()
                    trans = (v.get("translation_ru") or "").strip()
                    if not term or not trans:
                        continue
                    cur = conn.execute(
                        """
                        INSERT OR IGNORE INTO vocabulary
                        (language_code, term, translation_ru, ipa, part_of_speech, gender, example_target, example_ru, topic_tag, level, is_custom, next_review_date)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                        """,
                        (
                            lang, term, trans, v.get("ipa", ""), v.get("part_of_speech", ""),
                            v.get("gender", ""), v.get("example_target", ""), v.get("example_ru", ""),
                            topic, level, today_str,
                        ),
                    )
                    if cur.rowcount > 0:
                        added += 1
                conn.commit()
                conn.close()
                return self._send_json({"ok": True, "added": added, "total_generated": len(gen.get("vocabulary", [])), "topic": topic}, 201)

            m = re.match(r"^/api/vocab/(\d+)/review$", path)
            if m:
                vid = int(m.group(1))
                quality = int(body.get("quality", 3))
                updated = db.review_vocab_card(vid, quality, db_path=self.db_path)
                if not updated:
                    return self._send_json({"error": "Word not found"}, 404)
                return self._send_json({"item": updated})

            m = re.match(r"^/api/errors/(\d+)/rehab$", path)
            if m:
                eid = int(m.group(1))
                force_resolve = bool(body.get("resolve", False))
                if force_resolve:
                    conn = db.get_connection(self.db_path)
                    conn.execute(
                        "UPDATE error_journal SET status = 'resolved', rehab_streak = 3, updated_at = ? WHERE id = ?",
                        (datetime.now(timezone.utc).isoformat(), eid),
                    )
                    conn.commit()
                    row = conn.execute("SELECT * FROM error_journal WHERE id = ?", (eid,)).fetchone()
                    conn.close()
                    return self._send_json({"item": dict(row) if row else None})
                updated = db.rehabilitate_error(eid, bool(body.get("is_correct", True)), db_path=self.db_path)
                return self._send_json({"item": updated})

            if path == "/api/chat/sessions":
                lang = body.get("language_code", "en")
                scenario_id = body.get("scenario_id", "en_jku_office_hours")
                scenario = get_scenario_by_id(scenario_id)
                if not scenario:
                    return self._send_json({"error": "Scenario not found"}, 404)
                level = body.get("level") or scenario.get("default_level", "B1")
                conn = db.get_connection(self.db_path)
                cur = conn.execute(
                    "INSERT INTO chat_sessions (language_code, scenario_id, scenario_title, level) VALUES (?, ?, ?, ?)",
                    (lang, scenario["id"], scenario["title"], level),
                )
                sid = cur.lastrowid
                conn.execute(
                    "INSERT INTO chat_messages (session_id, role, content, translation_ru, feedback_json) VALUES (?, 'assistant', ?, ?, ?)",
                    (
                        sid,
                        scenario["opening"],
                        scenario["opening_ru"],
                        json.dumps({"hint_for_next_turn": scenario.get("starter_hint", "")}, ensure_ascii=False),
                    ),
                )
                conn.commit()
                sess = dict(conn.execute("SELECT * FROM chat_sessions WHERE id = ?", (sid,)).fetchone())
                msgs = []
                for r in conn.execute("SELECT * FROM chat_messages WHERE session_id = ? ORDER BY id ASC", (sid,)).fetchall():
                    md = dict(r)
                    md["feedback"] = json.loads(md.pop("feedback_json", "{}") or "{}")
                    msgs.append(md)
                conn.close()
                return self._send_json({"session": sess, "messages": msgs, "scenario": scenario}, 201)

            m = re.match(r"^/api/chat/sessions/(\d+)/message$", path)
            if m:
                sid = int(m.group(1))
                user_text = (body.get("content") or "").strip()
                if not user_text:
                    return self._send_json({"error": "Empty message"}, 400)

                conn = db.get_connection(self.db_path)
                sess = conn.execute("SELECT * FROM chat_sessions WHERE id = ?", (sid,)).fetchone()
                if not sess:
                    conn.close()
                    return self._send_json({"error": "Session not found"}, 404)

                scenario = get_scenario_by_id(sess["scenario_id"]) or SCENARIOS[0]
                history = [
                    dict(r)
                    for r in conn.execute("SELECT role, content FROM chat_messages WHERE session_id = ? ORDER BY id ASC", (sid,)).fetchall()
                ]
                settings = db.get_settings(self.db_path)
                ai_res = ai_service.generate_chat_reply(
                    settings=settings,
                    language_code=sess["language_code"],
                    scenario=scenario,
                    level=sess["level"],
                    history=history,
                    user_message=user_text,
                )

                feedback = ai_res.get("feedback", {})
                # Save user message with feedback attached
                cur_u = conn.execute(
                    "INSERT INTO chat_messages (session_id, role, content, feedback_json) VALUES (?, 'user', ?, ?)",
                    (sid, user_text, json.dumps(feedback, ensure_ascii=False)),
                )
                user_msg_id = cur_u.lastrowid

                # Save assistant reply
                cur_a = conn.execute(
                    "INSERT INTO chat_messages (session_id, role, content, translation_ru, feedback_json) VALUES (?, 'assistant', ?, ?, ?)",
                    (
                        sid,
                        ai_res["reply"],
                        ai_res.get("reply_translation_ru", ""),
                        json.dumps(
                            {
                                "hint_for_next_turn": ai_res.get("hint_for_next_turn", ""),
                                "ai_mode": ai_res.get("ai_mode", ""),
                                "suggested_vocab": feedback.get("suggested_vocab", []),
                            },
                            ensure_ascii=False,
                        ),
                    ),
                )
                asst_msg_id = cur_a.lastrowid
                conn.commit()
                conn.close()

                # Log grammar corrections to Error Journal automatically
                for corr in feedback.get("corrections", []):
                    if corr.get("wrong") and corr.get("correct"):
                        db.log_error(
                            language_code=sess["language_code"],
                            user_answer=corr["wrong"],
                            correct_answer=corr["correct"],
                            category=corr.get("category", "Грамматика"),
                            prompt_ru=f"Диалог: {sess['scenario_title']}",
                            explanation_ru=corr.get("explanation_ru", ""),
                            source="chat",
                            db_path=self.db_path,
                        )

                db.record_activity(sess["language_code"], xp=10, speaking=1, minutes=1.0, db_path=self.db_path)

                return self._send_json({
                    "user_message": {
                        "id": user_msg_id,
                        "role": "user",
                        "content": user_text,
                        "feedback": feedback,
                    },
                    "assistant_message": {
                        "id": asst_msg_id,
                        "role": "assistant",
                        "content": ai_res["reply"],
                        "translation_ru": ai_res.get("reply_translation_ru", ""),
                        "feedback": {
                            "hint_for_next_turn": ai_res.get("hint_for_next_turn", ""),
                            "ai_mode": ai_res.get("ai_mode", ""),
                            "suggested_vocab": feedback.get("suggested_vocab", []),
                        },
                    },
                    "ai_mode": ai_res.get("ai_mode", "offline_smart"),
                })

            if path == "/api/pdf/extract":
                b64 = (body.get("pdf_base64") or "").strip()
                if "," in b64:
                    b64 = b64.split(",", 1)[1]
                if not b64:
                    return self._send_json({"error": "PDF-файл не передан"}, 400)
                try:
                    raw_bytes = base64.b64decode(b64)
                except Exception:
                    return self._send_json({"error": "Некорректный формат PDF (base64)"}, 400)
                if len(raw_bytes) > 25 * 1024 * 1024:
                    return self._send_json({"error": "Файл слишком большой (максимум 25 МБ)"}, 413)
                page_from = int(body.get("page_from") or 1)
                page_to = int(body.get("page_to") or 0)
                res = pdf_extractor.extract_pdf_bytes(raw_bytes, page_from=page_from, page_to=page_to)
                if not res.get("ok"):
                    return self._send_json({"error": res.get("error", "Не удалось прочитать PDF")}, 400)
                return self._send_json(res)

            if path == "/api/topics/import-notes":
                lang = body.get("language_code", "en")
                title = (body.get("title") or "").strip() or "Мои конспекты"
                category = (body.get("category") or "").strip() or "JKU • Мои материалы"
                track = body.get("track", "jku_ai")
                level = body.get("level", "Uni")
                raw_notes = (body.get("notes") or "").strip()
                pdf_b64 = (body.get("pdf_base64") or "").strip()
                if "," in pdf_b64:
                    pdf_b64 = pdf_b64.split(",", 1)[1]
                if not raw_notes and not pdf_b64:
                    return self._send_json({"error": "Вставьте текст конспекта, список слов или загрузите PDF-файл"}, 400)

                settings = db.get_settings(self.db_path)
                gen = ai_service.generate_content_from_notes(
                    settings, lang, title, raw_notes, level, pdf_base64=pdf_b64
                )

                topic_id = f"custom_{uuid.uuid4().hex[:10]}"
                conn = db.get_connection(self.db_path)
                conn.execute(
                    """
                    INSERT INTO topics
                    (id, language_code, track, level, category, title, subtitle, icon, theory_md, key_patterns_json, sort_order, is_custom)
                    VALUES (?, ?, ?, ?, ?, ?, ?, 'sparkles', ?, '[]', 99, 1)
                    """,
                    (
                        topic_id,
                        lang,
                        track,
                        level,
                        category,
                        title,
                        f"Загруженный материал ({len(gen.get('exercises', []))} упражнений, {len(gen.get('vocabulary', []))} слов)",
                        gen.get("summary_md", ""),
                    ),
                )

                today_str = date.today().isoformat()
                vocab_added = 0
                for v in gen.get("vocabulary", []):
                    if not v.get("term"):
                        continue
                    conn.execute(
                        """
                        INSERT OR IGNORE INTO vocabulary
                        (language_code, term, translation_ru, ipa, part_of_speech, example_target, example_ru, topic_tag, level, is_custom, next_review_date)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                        """,
                        (
                            lang,
                            v["term"].strip(),
                            (v.get("translation_ru") or "").strip() or "—",
                            v.get("ipa", ""),
                            v.get("part_of_speech", "term"),
                            v.get("example_target", ""),
                            v.get("example_ru", ""),
                            title,
                            level,
                            today_str,
                        ),
                    )
                    vocab_added += 1

                ex_added = 0
                for idx, ex in enumerate(gen.get("exercises", [])):
                    if not ex.get("target_text"):
                        continue
                    ex_id = f"{topic_id}_ex_{idx + 1}"
                    conn.execute(
                        """
                        INSERT INTO exercises
                        (id, topic_id, language_code, prompt_ru, target_text, alternatives_json, native_variant, hint, explanation_ru, error_category, difficulty, is_custom)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
                        """,
                        (
                            ex_id,
                            topic_id,
                            lang,
                            ex.get("prompt_ru", "Переведите фразу"),
                            ex["target_text"].strip(),
                            json.dumps(ex.get("alternatives", []), ensure_ascii=False),
                            ex.get("native_variant", ex["target_text"]),
                            ex.get("hint", ""),
                            ex.get("explanation_ru", ""),
                            ex.get("error_category", "Лексика"),
                            level,
                        ),
                    )
                    ex_added += 1

                conn.commit()
                conn.close()
                return self._send_json({
                    "ok": True,
                    "topic_id": topic_id,
                    "title": title,
                    "vocab_added": vocab_added,
                    "exercises_added": ex_added,
                    "mode": gen.get("mode", "offline_parser"),
                }, 201)

            if path == "/api/writing/evaluate":
                lang = body.get("language_code", "en")
                task_id = body.get("task_id", "en_w_stage1_peel")
                custom_topic = (body.get("custom_topic") or "").strip()
                text_content = (body.get("text") or "").strip()
                if not text_content:
                    return self._send_json({"error": "Напишите текст перед проверкой"}, 400)

                task = get_writing_task_by_id(task_id)
                is_tb_writing = task_id.startswith("tb_write_")
                if not task and is_tb_writing:
                    tb_tid = task_id[len("tb_write_"):]
                    ch_wt = (TEXTBOOK_CHAPTERS.get(tb_tid) or {}).get("writing_task")
                    if ch_wt:
                        task = {
                            "id": task_id,
                            "stage": int(ch_wt.get("tier", 1)),
                            **ch_wt,
                        }
                if not task:
                    task = {
                        "id": task_id,
                        "title": custom_topic or body.get("title") or "Writing Practice",
                        "stage": int(body.get("tier") or body.get("stage") or 3),
                        "tier": int(body.get("tier") or body.get("stage") or 3),
                        "level": body.get("level") or "B2",
                        "min_words": int(body.get("min_words") or 60),
                        "max_words": int(body.get("max_words") or 220),
                        "min_sentences": int(body.get("min_sentences") or 3),
                        "min_paragraphs": int(body.get("min_paragraphs") or 1),
                        "target_phrases": body.get("target_phrases") or [],
                        "register": body.get("register") or "neutral",
                    }
                settings = db.get_settings(self.db_path)
                result = writing_evaluator.evaluate_academic_writing(
                    settings=settings,
                    language_code=lang,
                    task=task,
                    text=text_content,
                    custom_topic=custom_topic,
                )

                word_count = int(result.get("metrics", {}).get("word_count", 0))
                overall = int(result.get("overall_score", 0))
                title_saved = custom_topic if (task_id.endswith("_custom") and custom_topic) else task["title"]

                conn = db.get_connection(self.db_path)
                cur = conn.execute(
                    """
                    INSERT INTO writing_submissions
                    (language_code, task_id, task_title, stage, level, text_content, word_count, overall_score, rubric_json, feedback_json)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        lang,
                        task["id"],
                        title_saved,
                        int(task.get("stage", task.get("tier", 1))),
                        task.get("level", "B2–C1"),
                        text_content,
                        word_count,
                        overall,
                        json.dumps(result.get("rubric", {}), ensure_ascii=False),
                        json.dumps(result, ensure_ascii=False),
                    ),
                )
                sub_id = cur.lastrowid
                conn.commit()
                conn.close()

                # Auto-log real grammar/vocabulary issues into Error Journal
                for c in result.get("corrections", [])[:5]:
                    if c.get("wrong") and c.get("correct") and c.get("category") not in ("Академический стиль", "Пунктуация"):
                        db.log_error(
                            language_code=lang,
                            user_answer=c["wrong"],
                            correct_answer=c["correct"],
                            category=c.get("category", "Грамматика"),
                            prompt_ru=f"Письмо: {title_saved}",
                            explanation_ru=c.get("explanation_ru", ""),
                            source="writing",
                            db_path=self.db_path,
                        )

                db.record_activity(
                    lang,
                    xp=max(15, min(40, round(word_count / 4) if is_tb_writing else round(word_count / 6))),
                    drills=3 if is_tb_writing else 1,
                    minutes=max(2.0, round(word_count / 20, 1)),
                    db_path=self.db_path,
                )
                return self._send_json({"submission_id": sub_id, "evaluation": result}, 201)

            if path == "/api/import-backup":
                conn = db.get_connection(self.db_path)
                imported_vocab = 0
                for v in body.get("vocabulary", []):
                    if not v.get("term"):
                        continue
                    conn.execute(
                        """
                        INSERT OR IGNORE INTO vocabulary
                        (language_code, term, translation_ru, ipa, part_of_speech, gender, plural_form, verb_forms, example_target, example_ru, topic_tag, level, is_custom, repetitions, ease_factor, interval_days, next_review_date)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            v.get("language_code", "en"),
                            v["term"],
                            v.get("translation_ru", ""),
                            v.get("ipa", ""),
                            v.get("part_of_speech", ""),
                            v.get("gender", ""),
                            v.get("plural_form", ""),
                            v.get("verb_forms", ""),
                            v.get("example_target", ""),
                            v.get("example_ru", ""),
                            v.get("topic_tag", "Imported"),
                            v.get("level", "B1"),
                            v.get("is_custom", 1),
                            v.get("repetitions", 0),
                            v.get("ease_factor", 2.5),
                            v.get("interval_days", 0),
                            v.get("next_review_date", date.today().isoformat()),
                        ),
                    )
                    imported_vocab += 1
                conn.commit()
                conn.close()
                return self._send_json({"ok": True, "imported_vocab": imported_vocab})

            return self._send_json({"error": "Not found"}, 404)

        except Exception as exc:
            return self._send_json({"error": str(exc)}, 500)

    # ---- DELETE ----
    def do_DELETE(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            m = re.match(r"^/api/vocab/(\d+)$", path)
            if m:
                conn = db.get_connection(self.db_path)
                conn.execute("DELETE FROM vocabulary WHERE id = ?", (int(m.group(1)),))
                conn.commit()
                conn.close()
                return self._send_json({"ok": True})

            m = re.match(r"^/api/errors/(\d+)$", path)
            if m:
                conn = db.get_connection(self.db_path)
                conn.execute("DELETE FROM error_journal WHERE id = ?", (int(m.group(1)),))
                conn.commit()
                conn.close()
                return self._send_json({"ok": True})

            m = re.match(r"^/api/topics/([^/]+)$", path)
            if m:
                conn = db.get_connection(self.db_path)
                conn.execute("DELETE FROM topics WHERE id = ? AND is_custom = 1", (m.group(1),))
                conn.commit()
                conn.close()
                return self._send_json({"ok": True})

            m = re.match(r"^/api/writing/submissions/(\d+)$", path)
            if m:
                conn = db.get_connection(self.db_path)
                conn.execute("DELETE FROM writing_submissions WHERE id = ?", (int(m.group(1)),))
                conn.commit()
                conn.close()
                return self._send_json({"ok": True})

            return self._send_json({"error": "Not found"}, 404)
        except Exception as exc:
            return self._send_json({"error": str(exc)}, 500)


def run_server(host: str = "0.0.0.0", port: int = 8765) -> None:
    db.init_db()
    db.seed_initial_content()
    lan_ip = get_lan_ip()
    server = ThreadingHTTPServer((host, port), AppRequestHandler)
    print("\n" + "=" * 60)
    print("  Pavlingo / Personal Language Studio запущен!")
    print(f"  На этом Mac:      http://localhost:{port}")
    print(f"  На iPhone (Wi-Fi): http://{lan_ip}:{port}")
    print("  Совет для iPhone: откройте в Safari → Поделиться → На экран «Домой»")
    print("=" * 60 + "\n", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
        server.server_close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Language Learning Studio")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    run_server(args.host, args.port)
