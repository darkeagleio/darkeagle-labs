"""
DarkEagle Labs — Level Engine

Manages level loading, track management, and progression state.
"""
from typing import Optional, List, Tuple
from darkeagle_labs.models import Level, TRACKS, TRACK_RANGES
from darkeagle_labs.content.levels import ALL_LEVELS, LEVEL_MAP, LEVEL_NUM_MAP
from darkeagle_labs.content.secrets import ALL_SECRETS, SECRET_MAP
import darkeagle_labs.db as db


def get_level(level_id: str) -> Optional[Level]:
    return LEVEL_MAP.get(level_id.upper())


def get_level_by_number(number: int) -> Optional[Level]:
    return LEVEL_NUM_MAP.get(number)


def get_track_levels(track: str) -> List[Level]:
    track = track.upper()
    return [lvl for lvl in ALL_LEVELS if lvl.track == track]


def get_all_levels() -> List[Level]:
    return ALL_LEVELS


def get_next_level(current_id: str) -> Optional[Level]:
    current = LEVEL_MAP.get(current_id.upper())
    if not current:
        return None
    return LEVEL_NUM_MAP.get(current.number + 1)


def get_track_for_number(number: int) -> Optional[str]:
    for track, rng in TRACK_RANGES.items():
        if number in rng:
            return track
    return None


def is_level_accessible(level_id: str) -> Tuple[bool, str]:
    """
    Check if a level is accessible.
    All main levels are accessible (no gating in this version).
    Returns (accessible, reason).
    """
    level = get_level(level_id)
    if not level:
        return False, f"Level {level_id} not found."
    return True, "OK"


def get_completed_level_objects() -> List[Level]:
    completed_ids = db.get_completed_levels()
    return [LEVEL_MAP[lid] for lid in completed_ids if lid in LEVEL_MAP]


def get_track_completion(track: str) -> Tuple[int, int]:
    """Returns (completed, total) for a track."""
    track = track.upper()
    track_levels = get_track_levels(track)
    completed_ids = set(db.get_completed_levels())
    completed = sum(1 for lvl in track_levels if lvl.id in completed_ids)
    return completed, len(track_levels)


def is_track_complete(track: str) -> bool:
    completed, total = get_track_completion(track)
    return completed >= total


def get_overall_completion() -> Tuple[int, int]:
    completed_ids = set(db.get_completed_levels())
    main_completed = sum(1 for lvl in ALL_LEVELS if lvl.id in completed_ids)
    return main_completed, len(ALL_LEVELS)


def get_hint(level_id: str, hint_num: int) -> Optional[str]:
    """Get a specific hint for a level. hint_num is 1-indexed."""
    level = get_level(level_id) or SECRET_MAP.get(level_id.upper())
    if not level:
        return None
    idx = hint_num - 1
    if idx < 0 or idx >= len(level.hints):
        return None
    db.record_hint_usage(level_id, idx)
    return level.hints[idx]


def get_available_hints(level_id: str) -> int:
    """Returns number of hints available for a level."""
    level = get_level(level_id) or SECRET_MAP.get(level_id.upper())
    if not level:
        return 0
    return len(level.hints)


def get_secret_level(secret_id: str):
    return SECRET_MAP.get(secret_id.upper())


def get_current_track(completed_count: int) -> str:
    """Determine which track the operator is currently in based on progress."""
    if completed_count < 10:
        return "FOUNDATIONS"
    elif completed_count < 20:
        return "OPERATOR"
    elif completed_count < 30:
        return "ADVERSARIAL"
    else:
        return "INTELLIGENCE"


def format_level_list(track: Optional[str] = None) -> str:
    """Format level list for display."""
    completed_ids = set(db.get_completed_levels())
    lines = []

    tracks_to_show = [track.upper()] if track else TRACKS

    for t in tracks_to_show:
        levels = get_track_levels(t)
        if not levels:
            continue
        lines.append(f"\n  ── {t} ──")
        for lvl in levels:
            status = "✓" if lvl.id in completed_ids else "○"
            diff_marker = {"BASIC": "·", "INTERMEDIATE": "◦",
                           "ADVANCED": "●", "EXPERT": "◆"}.get(lvl.difficulty, "?")
            lines.append(
                f"  [{status}] {lvl.number:02d}. {lvl.title:<30s} "
                f"{diff_marker} {lvl.difficulty:<12s} {lvl.xp} XP"
            )

    return "\n".join(lines)
