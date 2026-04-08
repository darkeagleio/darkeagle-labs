"""
DarkEagle Labs — Domain Models
"""
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class Level:
    id: str
    title: str
    slug: str
    track: str
    number: int
    difficulty: str
    briefing: str
    objective: str
    instructions: str
    answer_format: str
    hints: List[str]
    validation: Dict[str, Any]
    completion_message: str
    xp: int


@dataclass
class SecretLevel:
    id: str
    title: str
    unlock_command: str
    unlock_condition: str
    unlock_description: str
    briefing: str
    objective: str
    instructions: str
    answer_format: str
    hints: List[str]
    validation: Dict[str, Any]
    completion_message: str
    xp: int


@dataclass
class Profile:
    handle: str
    xp: int = 0
    hints_used: int = 0
    total_attempts: int = 0
    created_at: Optional[str] = None


@dataclass
class Badge:
    id: str
    name: str
    description: str
    icon: str


@dataclass
class ValidationResult:
    success: bool
    score: float
    feedback: str
    matched_keywords: List[str] = field(default_factory=list)
    missing_keywords: List[str] = field(default_factory=list)


# Badge definitions
BADGES = [
    Badge("foundations_complete", "Foundations Complete",
          "Completed all 10 Foundations track missions", "◈"),
    Badge("operator_complete", "Operator Complete",
          "Completed all 10 Operator track missions", "◉"),
    Badge("adversarial_complete", "Adversarial Complete",
          "Completed all 10 Adversarial track missions", "◆"),
    Badge("intelligence_complete", "Intelligence Complete",
          "Completed all 10 Intelligence track missions", "◇"),
    Badge("no_hint_finisher", "Ghost Protocol",
          "Completed a full track without using any hints", "▲"),
    Badge("signal_hunter", "Signal Hunter",
          "Discovered a hidden signal in the system", "⊕"),
    Badge("hidden_access", "Hidden Access",
          "Unlocked at least 3 secret levels", "⊗"),
    Badge("darkeagle_operator", "DarkEagle Operator",
          "Completed all 40 levels across all tracks", "★"),
    Badge("darkeagle_black", "DarkEagle Black Badge",
          "Unlocked everything. You are the signal.", "⬡"),
]

BADGE_MAP = {b.id: b for b in BADGES}

TRACKS = ["FOUNDATIONS", "OPERATOR", "ADVERSARIAL", "INTELLIGENCE"]

TRACK_RANGES = {
    "FOUNDATIONS": range(1, 11),
    "OPERATOR": range(11, 21),
    "ADVERSARIAL": range(21, 31),
    "INTELLIGENCE": range(31, 41),
}
