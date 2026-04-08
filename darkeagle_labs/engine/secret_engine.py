"""
DarkEagle Labs — Secret Engine

Manages discovery and unlocking of secret levels.
Secret levels are not listed anywhere — they are found through play.
"""
from typing import Optional, Tuple
from darkeagle_labs.content.secrets import (
    ALL_SECRETS, SECRET_MAP, SECRET_COMMANDS, CLUE_COMMANDS
)
import darkeagle_labs.db as db


def handle_secret_command(command: str) -> Tuple[bool, str]:
    """
    Process a potentially secret command.
    Returns (was_secret, message).
    """
    cmd = command.lower().strip()

    # Check clue commands first (always available, no unlock needed)
    if cmd in CLUE_COMMANDS:
        return True, CLUE_COMMANDS[cmd]

    # Check if this is a secret unlock command
    if cmd in SECRET_COMMANDS:
        secret_id = SECRET_COMMANDS[cmd]
        secret = SECRET_MAP.get(secret_id)
        if not secret:
            return False, ""

        # Check unlock condition
        can_unlock, reason = _check_unlock_condition(secret)
        if not can_unlock:
            return True, (
                f"// SIGNAL DETECTED: {cmd.upper()}\n"
                f"// ACCESS DENIED — {reason}\n"
                f"// Complete the required prerequisite to access this sector."
            )

        # Try to unlock
        already_unlocked = db.is_secret_unlocked(secret_id)
        if already_unlocked:
            return True, (
                f"// SECTOR {secret.title.upper()} — ALREADY UNLOCKED\n"
                f"// Use: open {secret_id} to access this level."
            )

        db.unlock_secret(secret_id, f"command:{cmd}")
        return True, (
            f"// SIGNAL ACQUIRED: {cmd.upper()}\n"
            f"// ══════════════════════════════════════\n"
            f"// SECRET LEVEL UNLOCKED: {secret.title}\n"
            f"// ══════════════════════════════════════\n"
            f"// This sector is not on any map.\n"
            f"// Use: open {secret_id} to enter."
        )

    return False, ""


def check_automatic_unlocks() -> list:
    """
    Check for secrets that unlock automatically (no command required).
    Returns list of newly unlocked secret IDs.
    """
    newly_unlocked = []

    for secret in ALL_SECRETS:
        if secret.unlock_command is not None:
            continue  # Command-based — skip
        if db.is_secret_unlocked(secret.id):
            continue  # Already unlocked — skip

        can_unlock, _ = _check_unlock_condition(secret)
        if can_unlock:
            db.unlock_secret(secret.id, f"auto:{secret.unlock_condition}")
            newly_unlocked.append(secret.id)

    return newly_unlocked


def _check_unlock_condition(secret) -> Tuple[bool, str]:
    """Check if a secret's unlock condition is satisfied."""
    condition = secret.unlock_condition

    if condition.startswith("complete_level:"):
        level_id = condition.split(":")[1]
        if db.is_level_completed(level_id):
            return True, "OK"
        return False, f"Complete level {level_id} first"

    elif condition.startswith("complete_all_40"):
        completed = db.get_completed_levels()
        # Only count main levels (L01-L40)
        main_completed = [lid for lid in completed if lid.startswith("L")]
        if len(main_completed) >= 40:
            return True, "OK"
        remaining = 40 - len(main_completed)
        return False, f"{remaining} main levels remaining"

    elif condition.startswith("track_no_hints:"):
        track = condition.split(":")[1]
        from darkeagle_labs.engine.level_engine import get_track_levels, is_track_complete
        if not is_track_complete(track):
            return False, f"{track} track not complete"
        # Check if any hints were used in this track
        track_levels = get_track_levels(track)
        level_ids = [lvl.id for lvl in track_levels]
        hints_used = db.get_total_hints_used_for_track(track, level_ids)
        if hints_used > 0:
            return False, f"Hints were used in {track} track"
        return True, "OK"

    return False, "Unknown condition"


def get_unlocked_secrets():
    """Return list of unlocked SecretLevel objects."""
    unlocked_ids = db.get_unlocked_secrets()
    return [SECRET_MAP[sid] for sid in unlocked_ids if sid in SECRET_MAP]


def is_secret_level_id(level_id: str) -> bool:
    """Check if a level ID refers to a secret level."""
    return level_id.upper() in SECRET_MAP


def can_access_secret(secret_id: str) -> Tuple[bool, str]:
    """Check if a secret level can be accessed (must be unlocked first)."""
    if not db.is_secret_unlocked(secret_id.upper()):
        return False, "This sector is not unlocked. Keep exploring."
    return True, "OK"
