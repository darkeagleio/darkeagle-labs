"""
DarkEagle Labs — Badge Engine

Checks conditions and awards badges after level completion events.
"""
from typing import List
from darkeagle_labs.models import BADGE_MAP, BADGES
import darkeagle_labs.db as db
from darkeagle_labs.engine.level_engine import (
    get_track_levels, is_track_complete, get_overall_completion
)


def check_and_award_badges() -> List[str]:
    """
    Check all badge conditions and award any newly earned badges.
    Returns list of newly awarded badge IDs.
    """
    newly_awarded = []

    completed_ids = set(db.get_completed_levels())
    unlocked_secrets = db.get_unlocked_secrets()
    existing_badges = set(db.get_badges())

    # Track completion badges
    track_badge_map = {
        "FOUNDATIONS": "foundations_complete",
        "OPERATOR": "operator_complete",
        "ADVERSARIAL": "adversarial_complete",
        "INTELLIGENCE": "intelligence_complete",
    }

    for track, badge_id in track_badge_map.items():
        if badge_id not in existing_badges and is_track_complete(track):
            if db.award_badge(badge_id):
                newly_awarded.append(badge_id)
                existing_badges.add(badge_id)

    # Ghost Protocol: complete a full track without hints
    if "no_hint_finisher" not in existing_badges:
        from darkeagle_labs.models import TRACKS
        for track in TRACKS:
            if is_track_complete(track):
                track_levels = get_track_levels(track)
                level_ids = [lvl.id for lvl in track_levels]
                hints_used = db.get_total_hints_used_for_track(track, level_ids)
                if hints_used == 0:
                    if db.award_badge("no_hint_finisher"):
                        newly_awarded.append("no_hint_finisher")
                        existing_badges.add("no_hint_finisher")
                    break

    # Signal Hunter: unlocked at least one secret
    if "signal_hunter" not in existing_badges and len(unlocked_secrets) >= 1:
        if db.award_badge("signal_hunter"):
            newly_awarded.append("signal_hunter")
            existing_badges.add("signal_hunter")

    # Hidden Access: unlocked 3+ secret levels
    if "hidden_access" not in existing_badges and len(unlocked_secrets) >= 3:
        if db.award_badge("hidden_access"):
            newly_awarded.append("hidden_access")
            existing_badges.add("hidden_access")

    # DarkEagle Operator: all 40 main levels complete
    completed_count, total = get_overall_completion()
    if "darkeagle_operator" not in existing_badges and completed_count >= 40:
        if db.award_badge("darkeagle_operator"):
            newly_awarded.append("darkeagle_operator")
            existing_badges.add("darkeagle_operator")

    # DarkEagle Black Badge: all 40 + all 6 secrets complete + S6 complete
    secret_completed = [
        sid for sid in db.get_completed_levels() if sid.startswith("S")
    ]
    if (
        "darkeagle_black" not in existing_badges
        and completed_count >= 40
        and len(secret_completed) >= 6
    ):
        if db.award_badge("darkeagle_black"):
            newly_awarded.append("darkeagle_black")

    return newly_awarded


def get_badge_display() -> str:
    """Return formatted badge list for display."""
    earned_ids = set(db.get_badges())
    lines = []
    for badge in BADGES:
        if badge.id in earned_ids:
            lines.append(f"  {badge.icon} {badge.name}")
        else:
            lines.append(f"  · {badge.name} [locked]")
    return "\n".join(lines)


def format_new_badges(badge_ids: List[str]) -> str:
    """Format newly awarded badges for notification display."""
    if not badge_ids:
        return ""
    lines = ["╔═ BADGE AWARDED ═╗"]
    for bid in badge_ids:
        badge = BADGE_MAP.get(bid)
        if badge:
            lines.append(f"  {badge.icon} {badge.name}")
            lines.append(f"     {badge.description}")
    lines.append("╚═════════════════╝")
    return "\n".join(lines)
