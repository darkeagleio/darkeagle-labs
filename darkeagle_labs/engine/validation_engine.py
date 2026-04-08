"""
DarkEagle Labs — Validation Engine

Validates answers against level requirements.
Uses keyword scoring, pattern matching, and length checks.
Designed to be flexible — not exact-match only.
"""
import re
import string
from typing import Union
from darkeagle_labs.models import Level, SecretLevel, ValidationResult
from darkeagle_labs.utils.helpers import normalize_text, extract_words, keyword_present


def validate_answer(
    level: Union[Level, SecretLevel],
    answer: str,
) -> ValidationResult:
    """
    Validates a submitted answer against level requirements.
    Returns a ValidationResult with success flag, score, and feedback.
    """
    if not answer or len(answer.strip()) < 10:
        return ValidationResult(
            success=False,
            score=0.0,
            feedback="Answer too short. Operators don't submit empty reports.",
        )

    val = level.validation
    required_keywords = val.get("required_keywords", [])
    min_keywords = val.get("min_keywords", len(required_keywords))
    min_length = val.get("min_length", 50)
    pattern = val.get("pattern", None)
    bonus_keywords = val.get("bonus_keywords", [])

    norm_answer = normalize_text(answer)
    answer_words = extract_words(answer)

    # Length check
    if len(answer.strip()) < min_length:
        return ValidationResult(
            success=False,
            score=0.1,
            feedback=(
                f"Answer too brief. Minimum {min_length} characters required. "
                f"You submitted {len(answer.strip())}. Expand your analysis."
            ),
        )

    # Pattern check (if defined)
    if pattern:
        if not re.search(pattern, norm_answer, re.IGNORECASE):
            return ValidationResult(
                success=False,
                score=0.2,
                feedback=(
                    "Answer does not match the required format. "
                    "Re-read the instructions carefully."
                ),
            )

    # Keyword scoring
    matched = []
    missing = []

    for kw in required_keywords:
        kw_lower = kw.lower()
        # Check for substring match in normalized answer
        if kw_lower in norm_answer:
            matched.append(kw)
        else:
            # Try word-level matching with stemming
            found = False
            for word in answer_words:
                # Check if keyword is a prefix of the word (simple stemming)
                if len(kw_lower) >= 4 and word.startswith(kw_lower[:4]):
                    found = True
                    break
                if kw_lower == word:
                    found = True
                    break
            if found:
                matched.append(kw)
            else:
                missing.append(kw)

    matched_count = len(matched)
    score = matched_count / max(len(required_keywords), 1)

    # Bonus keyword scoring (improves feedback, does not affect pass/fail)
    bonus_matched = []
    for bkw in bonus_keywords:
        if bkw.lower() in norm_answer:
            bonus_matched.append(bkw)

    # Determine success
    if matched_count >= min_keywords:
        # Full score bonus for bonus keywords
        bonus_score = min(0.2, len(bonus_matched) * 0.05)
        final_score = min(1.0, score + bonus_score)

        feedback = _success_feedback(matched, bonus_matched, missing)
        return ValidationResult(
            success=True,
            score=final_score,
            feedback=feedback,
            matched_keywords=matched,
            missing_keywords=missing,
        )
    else:
        # Partial match
        needed = min_keywords - matched_count
        feedback = _failure_feedback(matched, missing, needed, min_keywords)
        return ValidationResult(
            success=False,
            score=score * 0.8,
            feedback=feedback,
            matched_keywords=matched,
            missing_keywords=missing,
        )


def _success_feedback(matched: list, bonus: list, missing: list) -> str:
    lines = ["ANSWER VALIDATED."]
    if bonus:
        lines.append(f"Strong coverage. Key concepts confirmed: {', '.join(matched[:4])}.")
        if bonus:
            lines.append(f"Depth indicators: {', '.join(bonus[:3])}.")
    else:
        lines.append(f"Core concepts confirmed: {', '.join(matched[:4])}.")
    if missing:
        lines.append(
            f"Note: The following concepts were not detected in your answer: "
            f"{', '.join(missing[:3])}. Consider whether they are relevant."
        )
    return " ".join(lines)


def _failure_feedback(
    matched: list, missing: list, needed: int, required: int
) -> str:
    lines = ["ANSWER INSUFFICIENT."]
    if matched:
        lines.append(f"Partial credit — detected: {', '.join(matched[:3])}.")
    lines.append(
        f"Missing {needed} of {required} required concept(s). "
        f"Not detected: {', '.join(missing[:4])}."
    )
    lines.append("Reread the instructions. Expand your analysis.")
    return " ".join(lines)


def normalize_command_input(text: str) -> str:
    """Normalize command input for processing."""
    return text.strip().lower()


def parse_command(raw_input: str):
    """Parse raw input into (command, args) tuple."""
    stripped = raw_input.strip()
    if not stripped:
        return None, []
    parts = stripped.split(None, 1)
    cmd = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""
    return cmd, args
