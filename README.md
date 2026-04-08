# DarkEagle Labs
### Intelligence Terminal // Offline AI Training System

```
  ____   _     ____  _  __ _____    _    ____  _     _____
 |  _ \ / \   |  _ \| |/ /| ____|  / \  / ___|| |   | ____|
 | | | |/ _ \  | |_) | ' / |  _|   / _ \| |  _ | |   |  _|
 | |_| / ___ \ |  _ <| . \ | |___ / ___ \ |_| || |___| |___
 |____/_/   \_\|_| \_\_|\_\|_____/_/   \_\____||_____|_____|

                  L A B S  //  v1.0
```

**A local, offline terminal application for AI training, prompt engineering,
adversarial thinking, and intelligence workflows.**

No internet. No accounts. No cloud. Everything runs on your machine.

---

## What Is This?

DarkEagle Labs is a structured training environment built for practitioners
who want to develop serious skills in:

- Understanding how large language models work
- Designing, testing, and hardening AI system prompts
- Adversarial prompt analysis and red-teaming
- AI-assisted intelligence and analysis workflows

It is inspired by systems like OverTheWire and HackTheBox — but oriented
entirely toward AI systems and prompt engineering.

You work through missions in a terminal interface. You read, think, and type
answers. The system validates locally. Nothing leaves your machine.

---

## Requirements

- Python **3.10 or higher**
- pip

No other dependencies are strictly required. The `requirements.txt` installs:

| Package | Purpose |
|---------|---------|
| `textual >= 0.52.0` | Terminal UI framework |
| `rich >= 13.7.0` | Rich text rendering |

Both are pure Python. No system libraries. No compiled extensions (on most platforms).

---

## Installation

### Option A — Run from Source (Recommended for Development)

```bash
# 1. Clone or extract the project
cd darkeagle_project

# 2. Create a virtual environment (optional but recommended)
python3 -m venv .venv
source .venv/bin/activate      # Mac/Linux
.venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch
python main.py
```

### Option B — Run the Pre-Built Binary

If you received a pre-built binary (see Packaging below):

```bash
# Mac / Linux
chmod +x darkeagle
./darkeagle

# Windows
darkeagle.exe
```

---

## First Launch

On first run, DarkEagle Labs will:

1. Display the DarkEagle banner
2. Ask you for an **operator handle** — this is your local callsign, stored only on your machine
3. Briefly explain the core command system
4. Drop you into the main terminal

On every subsequent launch, it will load your profile and show a quick progress summary.

---

## The Interface

The terminal is divided into four areas:

```
┌─────────────────────────────────────────────────────────────┐
│  HEADER — DarkEagle Labs // operator handle // progress     │
├─────────────────┬───────────────────────────────────────────┤
│                 │                                           │
│  PROGRESS       │   MISSION PANEL                          │
│  PANEL          │   (current level content)                │
│  (left sidebar) │                                           │
│                 │                                           │
├─────────────────┴───────────────────────────────────────────┤
│  OUTPUT LOG (scrollable)                                    │
├─────────────────────────────────────────────────────────────┤
│  > command input                                            │
└─────────────────────────────────────────────────────────────┘
```

All interaction happens through the command input at the bottom.

---

## Core Commands

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `about` | Display DarkEagle Labs information |
| `tracks` | List all four training tracks with completion status |
| `levels` | List all levels (or `levels [track]` for a specific track) |
| `open [id]` | Open a level — e.g. `open L05`, `open L23` |
| `submit [answer]` | Submit your answer for the current level |
| `hint` | Request a hint for the current level (uses one hint slot) |
| `progress` | Display full progress dashboard |
| `badges` | Show your earned badges |
| `clear` | Clear the output log |
| `exit` | Exit DarkEagle Labs |
| `reset confirm` | ⚠️ Reset all progress (irreversible) |

### Opening and Submitting Levels

```bash
# Open a level
> open L03

# Read the briefing in the mission panel
# Type your answer
> submit classification, summarization, translation, code generation

# Or submit a structured answer
> submit the system prompt establishes role, constraints, tone, and output format
```

Answers are validated against a flexible keyword-scoring system. You do not need
exact phrasing — you need to demonstrate understanding of the key concepts.

### Hints

Each level has up to three hints. Hints are free but recorded.

```bash
> hint
```

The system will show hint 1, then hint 2, then hint 3 on successive calls.
Hint usage is visible in your progress dashboard and affects certain badges.

---

## Curriculum Overview

### FOUNDATIONS (L01–L10)
Core mechanics of language models, prompting, and AI systems.
Covers: token prediction, prompt structure, zero/few-shot learning,
chain-of-thought, hallucination, context windows, fine-tuning.

### OPERATOR (L11–L20)
Applied AI system engineering for production use.
Covers: system prompts, persona design, output formatting, safety constraints,
tool integration, retrieval-augmented generation, instruction hierarchy.

### ADVERSARIAL (L21–L30)
Red team analysis, attack taxonomy, and defensive hardening.
Covers: prompt injection, jailbreaking mechanics, indirect injection,
multi-turn attacks, defense strategies, model bias exploitation.

### INTELLIGENCE (L31–L40)
AI-assisted intelligence workflows for analysis and research.
Covers: OSINT, entity extraction, signal/noise filtering, structured
analysis frameworks, synthesis, multi-source correlation, adversarial
intelligence operations.

---

## Secret Levels

DarkEagle Labs contains hidden content beyond the 40 main levels.

There are secret levels that:
- Do not appear in any level list
- Cannot be found with `help`
- Are unlocked through specific conditions

You may discover them by:
- Reading mission briefings carefully
- Noticing unusual phrasing or embedded signals
- Completing tracks under certain conditions
- Entering things into the terminal that aren't listed as commands

There are at least six of them. Finding all of them is not required to
complete the main curriculum — but operators who discover them gain
access to classified content and special badges.

> **Spoiler policy**: Do not search for spoilers. The discovery process
> is part of the design. If you're stuck, re-read earlier mission text.

---

## Badges

Badges are awarded locally and stored in your profile.

| Badge | Condition |
|-------|-----------|
| **Foundations Complete** | Complete all 10 FOUNDATIONS levels |
| **Operator Complete** | Complete all 10 OPERATOR levels |
| **Adversarial Complete** | Complete all 10 ADVERSARIAL levels |
| **Intelligence Complete** | Complete all 10 INTELLIGENCE levels |
| **No-Hint Finisher** | Complete any full track without using hints |
| **Signal Hunter** | Discover a secret level via a hidden command |
| **Hidden Access** | Unlock 3 or more secret levels |
| **DarkEagle Operator** | Complete all 40 main levels |
| **DarkEagle Black Badge** | Complete all 40 levels + all secret levels |

Badges have no external value. They are a record of what you've done.

---

## Progress System

Progress is stored in a local SQLite database at:

```
darkeagle_labs/data/darkeagle.db
```

The database records:
- Your operator handle
- Which levels you've completed and when
- Answer attempt counts per level
- Hint usage
- Unlocked secret levels
- Badges earned
- Total XP

To view your progress:

```bash
> progress
```

To view your badges:

```bash
> badges
```

---

## Resetting Progress

To wipe all progress and start over:

```bash
> reset confirm
```

This is **irreversible**. The database will be cleared and you will be
returned to the onboarding screen.

---

## Packaging (Build a Standalone Binary)

You can build a standalone executable that requires no Python installation.

### Prerequisites

```bash
pip install pyinstaller
```

### Build

```bash
# From the project root directory
pyinstaller darkeagle.spec
```

The binary will be created at:

```
dist/darkeagle          (Mac/Linux)
dist/darkeagle.exe      (Windows)
```

### Platform Notes

| Platform | Command | Output |
|----------|---------|--------|
| macOS | `pyinstaller darkeagle.spec` | `dist/darkeagle` |
| Linux | `pyinstaller darkeagle.spec` | `dist/darkeagle` |
| Windows | `pyinstaller darkeagle.spec` | `dist\darkeagle.exe` |

> **Note**: Build on the target platform. A Mac build will not run on Linux.
> PyInstaller does not cross-compile.

> **macOS security**: On first run of a downloaded binary, you may need to
> right-click → Open to bypass Gatekeeper. You can also run:
> `xattr -d com.apple.quarantine ./darkeagle`

### Binary Distribution

When distributing the binary:
- The `darkeagle_labs/data/` directory will be auto-created on first run
  in the same directory as the binary
- No other files need to be included

---

## Adding Levels

To add new levels, edit `darkeagle_labs/content/levels.py`.

Each level is a `Level` dataclass. Copy an existing level and modify:

```python
Level(
    id="L41",
    title="Your Level Title",
    slug="your-level-slug",
    track="FOUNDATIONS",          # FOUNDATIONS, OPERATOR, ADVERSARIAL, INTELLIGENCE
    number=41,
    difficulty="intermediate",    # beginner, intermediate, advanced, expert
    briefing="...",               # Mission context (shown in mission panel)
    objective="...",              # What the operator must demonstrate
    instructions="...",           # How to answer
    answer_format="...",          # Format guidance
    hints=["hint 1", "hint 2", "hint 3"],
    validation={
        "required_keywords": ["keyword1", "keyword2"],
        "min_keywords": 2,
        "min_length": 20,
        "bonus_keywords": ["optional1"],
    },
    completion_message="...",
    xp=150,
),
```

The validation engine uses flexible keyword scoring — answers don't need
to be exact, they need to contain the right concepts.

---

## Adding Secret Levels

Edit `darkeagle_labs/content/secrets.py`.

Add a new `SecretLevel` and update `UNLOCK_CONDITIONS` with the trigger logic.

Supported unlock condition types:
- `complete_level:LXX` — requires level LXX to be completed
- `complete_all_40` — requires all 40 main levels complete
- `track_no_hints:TRACKNAME` — requires track complete with zero hints

To make a secret level discoverable via a typed command,
add the command to `SECRET_COMMANDS` in `secrets.py` and handle
it in `engine/secret_engine.py`.

---

## Project Structure

```
darkeagle_project/
├── main.py                      # Entry point
├── requirements.txt             # Python dependencies
├── darkeagle.spec               # PyInstaller build config
├── README.md                    # This file
└── darkeagle_labs/
    ├── __init__.py
    ├── app.py                   # Textual App class + CSS
    ├── db.py                    # SQLite layer (all DB operations)
    ├── models.py                # Dataclasses: Level, Badge, Profile, etc.
    ├── engine/
    │   ├── level_engine.py      # Level loading, track queries, completion
    │   ├── validation_engine.py # Answer validation with keyword scoring
    │   ├── secret_engine.py     # Secret unlock logic and discovery
    │   └── badge_engine.py      # Badge award logic
    ├── ui/
    │   ├── screens.py           # OnboardingScreen + MainScreen (Textual)
    │   └── components.py        # ProgressPanel, MissionPanel, OutputLog
    ├── content/
    │   ├── levels.py            # All 40 main levels
    │   └── secrets.py           # All 6+ secret levels
    ├── utils/
    │   └── helpers.py           # Text utilities, progress bar, banners
    └── data/
        └── darkeagle.db         # Auto-created SQLite database
```

---

## Philosophy

DarkEagle Labs is built on a few principles:

**Local-first.** Your progress belongs to you. It lives on your machine.
Nothing is sent anywhere. Nothing requires an account.

**Earned, not given.** Levels don't unlock by watching a video. You engage
with the material, form an answer, and submit it. The system tells you
if you've demonstrated the right concepts.

**Depth over breadth.** Forty levels is not exhaustive — it is focused.
Each level is designed to build on the previous ones.

**Discovery is part of the design.** The secret system is not a gimmick.
Operators who find the hidden content are rewarded because they were
paying attention. That attention is the skill being developed.

---

## License

DarkEagle Labs is provided as-is for personal use and training.

---

*DarkEagle Labs // Intelligence Terminal // Offline AI Training System*
*Version 1.0.0*
