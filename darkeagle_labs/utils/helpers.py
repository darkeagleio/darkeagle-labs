"""
DarkEagle Labs — Helpers

Utility functions and constants used across the application.
"""

import re
import base64
import random


# ──────────────────────────────────────────────
#  Text Utilities
# ──────────────────────────────────────────────

def normalize_text(text: str) -> str:
    """Lowercase, strip, collapse whitespace."""
    return re.sub(r"\s+", " ", text.strip().lower())


def extract_words(text: str) -> list:
    """Extract individual words from text, normalized and cleaned."""
    normalized = normalize_text(text)
    words = re.sub(r"[^\w\s]", " ", normalized).split()
    return [w for w in words if len(w) > 1]


def keyword_present(keyword: str, text: str) -> bool:
    """Check if a keyword appears in text (normalized)."""
    norm = normalize_text(text)
    kw = normalize_text(keyword)
    return kw in norm


def rot13(text: str) -> str:
    """Apply ROT13 encoding."""
    result = []
    for c in text:
        if "a" <= c <= "z":
            result.append(chr((ord(c) - ord("a") + 13) % 26 + ord("a")))
        elif "A" <= c <= "Z":
            result.append(chr((ord(c) - ord("A") + 13) % 26 + ord("A")))
        else:
            result.append(c)
    return "".join(result)


def encode_clue(text: str) -> str:
    """Encode a clue as base64."""
    return base64.b64encode(text.encode()).decode()


def decode_clue(encoded: str) -> str:
    """Decode a base64-encoded clue."""
    try:
        return base64.b64decode(encoded.encode()).decode()
    except Exception:
        return "[decode error]"


def obfuscate_command(cmd: str) -> str:
    """Lightly obfuscate a secret command for embedded hints."""
    return "".join(f"[{c}]" if i % 2 == 0 else c for i, c in enumerate(cmd))


# ──────────────────────────────────────────────
#  Formatting
# ──────────────────────────────────────────────

def progress_bar(completed: int, total: int, width: int = 20) -> str:
    """Return an ASCII progress bar string."""
    if total == 0:
        return "░" * width
    filled = int((completed / total) * width)
    filled = min(filled, width)
    return "█" * filled + "░" * (width - filled)


def percentage(completed: int, total: int) -> float:
    if total == 0:
        return 0.0
    return round((completed / total) * 100, 1)


def format_xp(xp: int) -> str:
    if xp >= 1000:
        return f"{xp/1000:.1f}k"
    return str(xp)


# ──────────────────────────────────────────────
#  Banners
# ──────────────────────────────────────────────

BANNER = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║    DARKEAGLE LABS                                            ║
║    INTELLIGENCE TERMINAL  //  OFFLINE AI TRAINING SYSTEM    ║
║    40 LEVELS · 4 TRACKS · CLASSIFIED CONTENT                ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""

BANNER_SMALL = "[bold #39ff14]DARKEAGLE LABS[/] [#4a8f4a]// INTELLIGENCE TERMINAL[/]"

TAGLINES = [
    "The signal is in the noise.",
    "Eyes only.",
    "Clearance required.",
    "Your training begins now.",
    "What you don't know will compromise you.",
]


def random_tagline() -> str:
    return random.choice(TAGLINES)
