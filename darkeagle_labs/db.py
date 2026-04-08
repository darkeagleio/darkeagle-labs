"""
DarkEagle Labs — Local Database Layer (SQLite)
"""
import sqlite3
import os
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Tuple


def get_db_path() -> str:
    data_dir = Path(__file__).parent / "data"
    data_dir.mkdir(exist_ok=True)
    return str(data_dir / "darkeagle.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS profile (
            id INTEGER PRIMARY KEY,
            handle TEXT NOT NULL,
            xp INTEGER DEFAULT 0,
            hints_used INTEGER DEFAULT 0,
            total_attempts INTEGER DEFAULT 0,
            created_at TEXT NOT NULL
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS completed_levels (
            id INTEGER PRIMARY KEY,
            level_id TEXT NOT NULL UNIQUE,
            completed_at TEXT NOT NULL,
            attempts INTEGER DEFAULT 1,
            hints_used INTEGER DEFAULT 0,
            xp_earned INTEGER DEFAULT 0
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS attempts (
            id INTEGER PRIMARY KEY,
            level_id TEXT NOT NULL,
            answer TEXT NOT NULL,
            success INTEGER NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS unlocked_secrets (
            id INTEGER PRIMARY KEY,
            secret_id TEXT NOT NULL UNIQUE,
            unlocked_at TEXT NOT NULL,
            unlock_method TEXT NOT NULL
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS badges (
            id INTEGER PRIMARY KEY,
            badge_id TEXT NOT NULL UNIQUE,
            awarded_at TEXT NOT NULL
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS hint_usage (
            id INTEGER PRIMARY KEY,
            level_id TEXT NOT NULL,
            hint_index INTEGER NOT NULL,
            used_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def is_first_run() -> bool:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM profile")
    count = c.fetchone()[0]
    conn.close()
    return count == 0


def create_profile(handle: str) -> None:
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO profile (handle, xp, hints_used, total_attempts, created_at) VALUES (?,?,?,?,?)",
        (handle, 0, 0, 0, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def get_profile() -> Optional[dict]:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM profile LIMIT 1")
    row = c.fetchone()
    conn.close()
    if row:
        return dict(row)
    return None


def update_profile_handle(handle: str) -> None:
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE profile SET handle=?", (handle,))
    conn.commit()
    conn.close()


def add_xp(amount: int) -> None:
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE profile SET xp = xp + ?", (amount,))
    conn.commit()
    conn.close()


def increment_attempts() -> None:
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE profile SET total_attempts = total_attempts + 1", )
    conn.commit()
    conn.close()


def complete_level(level_id: str, attempts: int, hints: int, xp: int) -> None:
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO completed_levels (level_id, completed_at, attempts, hints_used, xp_earned) VALUES (?,?,?,?,?)",
            (level_id, datetime.now().isoformat(), attempts, hints, xp)
        )
        c.execute("UPDATE profile SET xp = xp + ?", (xp,))
    except sqlite3.IntegrityError:
        pass
    conn.commit()
    conn.close()


def get_completed_levels() -> List[str]:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT level_id FROM completed_levels")
    rows = c.fetchall()
    conn.close()
    return [row["level_id"] for row in rows]


def is_level_completed(level_id: str) -> bool:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM completed_levels WHERE level_id=?", (level_id,))
    count = c.fetchone()[0]
    conn.close()
    return count > 0


def record_attempt(level_id: str, answer: str, success: bool) -> int:
    """Records attempt and returns total attempt count for this level."""
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO attempts (level_id, answer, success, timestamp) VALUES (?,?,?,?)",
        (level_id, answer[:500], 1 if success else 0, datetime.now().isoformat())
    )
    c.execute("UPDATE profile SET total_attempts = total_attempts + 1")
    c.execute("SELECT COUNT(*) FROM attempts WHERE level_id=?", (level_id,))
    count = c.fetchone()[0]
    conn.commit()
    conn.close()
    return count


def get_attempt_count(level_id: str) -> int:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM attempts WHERE level_id=?", (level_id,))
    count = c.fetchone()[0]
    conn.close()
    return count


def record_hint_usage(level_id: str, hint_index: int) -> None:
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO hint_usage (level_id, hint_index, used_at) VALUES (?,?,?)",
        (level_id, hint_index, datetime.now().isoformat())
    )
    c.execute("UPDATE profile SET hints_used = hints_used + 1")
    conn.commit()
    conn.close()


def get_hints_used_for_level(level_id: str) -> int:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM hint_usage WHERE level_id=?", (level_id,))
    count = c.fetchone()[0]
    conn.close()
    return count


def get_total_hints_used_for_track(track: str, track_level_ids: List[str]) -> int:
    conn = get_connection()
    c = conn.cursor()
    placeholders = ",".join("?" * len(track_level_ids))
    c.execute(
        f"SELECT COUNT(*) FROM hint_usage WHERE level_id IN ({placeholders})",
        track_level_ids
    )
    count = c.fetchone()[0]
    conn.close()
    return count


def unlock_secret(secret_id: str, method: str) -> bool:
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO unlocked_secrets (secret_id, unlocked_at, unlock_method) VALUES (?,?,?)",
            (secret_id, datetime.now().isoformat(), method)
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False


def get_unlocked_secrets() -> List[str]:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT secret_id FROM unlocked_secrets")
    rows = c.fetchall()
    conn.close()
    return [row["secret_id"] for row in rows]


def is_secret_unlocked(secret_id: str) -> bool:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM unlocked_secrets WHERE secret_id=?", (secret_id,))
    count = c.fetchone()[0]
    conn.close()
    return count > 0


def award_badge(badge_id: str) -> bool:
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO badges (badge_id, awarded_at) VALUES (?,?)",
            (badge_id, datetime.now().isoformat())
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False


def get_badges() -> List[str]:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT badge_id FROM badges")
    rows = c.fetchall()
    conn.close()
    return [row["badge_id"] for row in rows]


def has_badge(badge_id: str) -> bool:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM badges WHERE badge_id=?", (badge_id,))
    count = c.fetchone()[0]
    conn.close()
    return count > 0


def reset_all_progress() -> None:
    conn = get_connection()
    c = conn.cursor()
    for table in ["profile", "completed_levels", "attempts",
                   "unlocked_secrets", "badges", "hint_usage"]:
        c.execute(f"DELETE FROM {table}")
    conn.commit()
    conn.close()


def get_stats() -> dict:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM completed_levels")
    completed = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM unlocked_secrets")
    secrets = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM badges")
    badges = c.fetchone()[0]
    c.execute("SELECT xp, hints_used, total_attempts FROM profile LIMIT 1")
    row = c.fetchone()
    conn.close()
    if row:
        return {
            "completed_levels": completed,
            "unlocked_secrets": secrets,
            "badges": badges,
            "xp": row["xp"],
            "hints_used": row["hints_used"],
            "total_attempts": row["total_attempts"],
        }
    return {}
