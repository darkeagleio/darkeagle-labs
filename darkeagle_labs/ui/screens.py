"""
DarkEagle Labs — Screens

OnboardingScreen: First-run experience
MainScreen: Primary operator interface
"""
from textual.screen import Screen
from textual.app import ComposeResult
from textual.widgets import Static, Input, Footer, RichLog
from textual.containers import Container, Vertical, Horizontal
from textual.binding import Binding
from rich.text import Text
from darkeagle_labs.utils.helpers import BANNER_SMALL


ONBOARDING_TEXT = """[bold #39ff14]
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║         D A R K E A G L E   L A B S                     ║
║                                                          ║
║         INTELLIGENCE TERMINAL  //  v1.0                  ║
║         OFFLINE AI TRAINING SYSTEM                       ║
║         40 LEVELS · 4 TRACKS · CLASSIFIED CONTENT        ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
[/]
[#7fff7f]
This is DarkEagle Labs — a local, offline training platform for
AI systems, prompt engineering, adversarial thinking, and
intelligence workflows.

There are no accounts. No leaderboards. No internet required.
Progress is stored locally. Everything runs on your machine.

40 levels across 4 tracks:
  FOUNDATIONS (1–10)   · Core AI and prompting mechanics
  OPERATOR    (11–20)  · Production AI system engineering
  ADVERSARIAL (21–30)  · Attack analysis and red team techniques
  INTELLIGENCE (31–40) · AI-assisted intelligence workflows

There are also things not on this list.
Pay attention. The signals are in the content.
[/]
[bold #ffaa00]
Enter your operator handle to begin.
Handles are local identifiers. Choose wisely.
[/]"""


class OnboardingScreen(Screen):
    """First-run onboarding screen."""

    CSS = """
    OnboardingScreen {
        background: #050f05;
    }
    #onboard-content {
        height: 1fr;
        overflow-y: auto;
        padding: 0 2;
    }
    #handle-container {
        height: 3;
        background: #0d1a0d;
        border-top: solid #1a3d1a;
        padding: 0 2;
        align: left middle;
    }
    #handle-label {
        width: 20;
        color: #39ff14;
        padding: 0 1 0 0;
    }
    #handle-input {
        width: 1fr;
        background: #050f05;
        color: #39ff14;
        border: solid #1a3d1a;
    }
    """

    def compose(self) -> ComposeResult:
        with Container(id="onboard-content"):
            yield Static(ONBOARDING_TEXT, id="onboard-text")
        with Horizontal(id="handle-container"):
            yield Static("OPERATOR HANDLE: ", id="handle-label")
            yield Input(
                placeholder="enter callsign...",
                id="handle-input",
                password=False,
            )

    def on_input_submitted(self, event: Input.Submitted) -> None:
        handle = event.value.strip()
        if not handle:
            return
        if len(handle) < 2:
            self.app.notify("Handle too short. Minimum 2 characters.", severity="warning")
            return
        if len(handle) > 24:
            self.app.notify("Handle too long. Maximum 24 characters.", severity="warning")
            return
        # Clean handle
        import re
        clean = re.sub(r"[^a-zA-Z0-9_\-]", "", handle)
        if not clean:
            self.app.notify("Handle must contain alphanumeric characters.", severity="warning")
            return

        import darkeagle_labs.db as db
        db.create_profile(clean)
        self.app.pop_screen()
        self.app.push_screen("main")


class MainScreen(Screen):
    """Primary operator interface."""

    BINDINGS = [
        Binding("ctrl+c", "quit_app", "Quit", show=True),
        Binding("ctrl+l", "clear_log", "Clear", show=False),
        Binding("escape", "focus_input", "Focus Input", show=False),
    ]

    CSS = """
    MainScreen {
        background: #050f05;
        layout: vertical;
    }
    #header-bar {
        height: 3;
        background: #0d1a0d;
        border-bottom: solid #1a3d1a;
        align: left middle;
        padding: 0 2;
        color: #39ff14;
    }
    #header-title {
        width: 1fr;
        color: #39ff14;
        text-style: bold;
    }
    #header-level {
        width: 30;
        text-align: right;
        color: #4a8f4a;
    }
    #main-body {
        height: 1fr;
        layout: horizontal;
    }
    #progress-panel {
        width: 36;
        height: 100%;
        background: #0d1a0d;
        border-right: solid #1a3d1a;
        padding: 1 1;
        color: #39ff14;
        overflow-y: auto;
    }
    #mission-panel {
        width: 1fr;
        height: 100%;
        background: #080f08;
        padding: 1 2;
        color: #c8e6c8;
        overflow-y: auto;
    }
    #output-area {
        height: 10;
        background: #050f05;
        border-top: solid #1a3d1a;
    }
    #output-log {
        height: 8;
        background: #050f05;
        padding: 0 2;
        overflow-y: auto;
        scrollbar-color: #1a6b1a #050f05;
    }
    #input-bar {
        height: 3;
        background: #0d1a0d;
        border-top: solid #1a3d1a;
        align: left middle;
        padding: 0 2;
    }
    #prompt-label {
        width: 4;
        color: #39ff14;
        text-style: bold;
    }
    #command-input {
        width: 1fr;
        background: #050f05;
        color: #39ff14;
        border: none;
        border-bottom: solid #1a3d1a;
    }
    #command-input:focus {
        border: none;
        border-bottom: solid #39ff14;
    }
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._current_level_id = None
        self._hint_index = 0

    def compose(self) -> ComposeResult:
        with Horizontal(id="header-bar"):
            yield Static(
                "[bold #39ff14]DARKEAGLE LABS[/] [#4a8f4a]// INTELLIGENCE TERMINAL[/]",
                id="header-title"
            )
            yield Static("", id="header-level")

        with Horizontal(id="main-body"):
            yield Static("", id="progress-panel")
            yield Static("", id="mission-panel")

        with Container(id="output-area"):
            yield RichLog(id="output-log", highlight=True, markup=True)

        with Horizontal(id="input-bar"):
            yield Static("[bold #39ff14]> [/]", id="prompt-label")
            yield Input(
                placeholder="type a command... (help for reference)",
                id="command-input",
            )

    def on_mount(self) -> None:
        self._refresh_progress()
        self._show_welcome()
        self.query_one("#command-input").focus()

    def _refresh_progress(self) -> None:
        """Rebuild progress panel."""
        import darkeagle_labs.db as db
        from darkeagle_labs.engine.level_engine import (
            get_overall_completion, get_track_completion
        )
        from darkeagle_labs.utils.helpers import progress_bar, percentage, format_xp
        from darkeagle_labs.models import TRACKS

        profile = db.get_profile()
        if not profile:
            return

        completed, total = get_overall_completion()
        pct = percentage(completed, total)
        bar = progress_bar(completed, total, 16)
        xp = profile.get("xp", 0)
        hints = profile.get("hints_used", 0)
        attempts = profile.get("total_attempts", 0)
        secrets = len(db.get_unlocked_secrets())
        badges = len(db.get_badges())
        handle = profile.get("handle", "UNKNOWN")

        track_lines = []
        for track in TRACKS:
            tc, tt = get_track_completion(track)
            tbar = progress_bar(tc, tt, 10)
            short = track
            track_lines.append(f"[#1a6b1a]{short}[/] [{tbar}] {tc}/{tt}")

        content = (
            f"[bold #39ff14]OPERATOR[/]\n"
            f"[#1a6b1a]{'─' * 22}[/]\n"
            f"[#7fff7f]ID:[/]   [bold]{handle}[/]\n"
            f"[#7fff7f]XP:[/]   [bold #ffaa00]{format_xp(xp)}[/]\n"
            f"\n"
            f"[bold #39ff14]PROGRESS[/]\n"
            f"[#1a6b1a]{'─' * 22}[/]\n"
            f"[#7fff7f]{completed}/{total} levels[/] [bold]{pct}%[/]\n"
            f"[#1a6b1a][{bar}][/]\n"
            f"\n"
            f"[bold #39ff14]TRACKS[/]\n"
            f"[#1a6b1a]{'─' * 22}[/]\n"
            + "\n".join(track_lines) +
            f"\n\n"
            f"[bold #39ff14]STATS[/]\n"
            f"[#1a6b1a]{'─' * 22}[/]\n"
            f"[#7fff7f]Secrets:[/] [bold]{secrets}[/]\n"
            f"[#7fff7f]Badges:[/]  [bold]{badges}[/]\n"
            f"[#7fff7f]Attempts:[/]{attempts}\n"
            f"[#7fff7f]Hints:[/]   {hints}\n"
        )
        self.query_one("#progress-panel").update(content)

    def _show_welcome(self) -> None:
        import darkeagle_labs.db as db
        from darkeagle_labs.engine.level_engine import get_overall_completion

        profile = db.get_profile()
        handle = profile.get("handle", "OPERATOR") if profile else "OPERATOR"
        completed, total = get_overall_completion()
        secrets = len(db.get_unlocked_secrets())
        badges = len(db.get_badges())

        content = (
            f"[bold #39ff14]╔══════════════════════════════════════════════════════╗[/]\n"
            f"[bold #39ff14]║   D A R K E A G L E   L A B S                       ║[/]\n"
            f"[bold #39ff14]║   INTELLIGENCE TERMINAL  //  v1.0                    ║[/]\n"
            f"[bold #39ff14]╚══════════════════════════════════════════════════════╝[/]\n"
            f"\n"
            f"[#7fff7f]Welcome back, operator [bold]{handle}[/].[/]\n"
            f"\n"
            f"[#4a8f4a]Status:[/] {completed}/{total} levels complete · "
            f"{secrets} secrets found · {badges} badges earned\n"
            f"\n"
            f"[bold #ffaa00]COMMAND REFERENCE[/]\n"
            f"[#2a5a2a]{'─' * 52}[/]\n"
            f"  [bold #39ff14]levels[/]           list all levels\n"
            f"  [bold #39ff14]open [n|id][/]       open level by number or ID\n"
            f"  [bold #39ff14]submit <answer>[/]   submit answer for current level\n"
            f"  [bold #39ff14]hint [n][/]           get hint n (default: next hint)\n"
            f"  [bold #39ff14]progress[/]          full progress dashboard\n"
            f"  [bold #39ff14]badges[/]            view earned badges\n"
            f"  [bold #39ff14]tracks[/]            track overview\n"
            f"  [bold #39ff14]about[/]             about DarkEagle Labs\n"
            f"  [bold #39ff14]clear[/]             clear output log\n"
            f"  [bold #39ff14]exit[/]              terminate session\n"
            f"\n"
            f"[#2a5a2a]// The system is active. The signal is waiting.[/]\n"
            f"[#1a4a1a]// Start with: open 1[/]\n"
        )
        self.query_one("#mission-panel").update(content)
        self._update_header()

    def _update_header(self, extra: str = "") -> None:
        import darkeagle_labs.db as db
        profile = db.get_profile()
        handle = profile.get("handle", "???") if profile else "???"
        from darkeagle_labs.engine.level_engine import get_overall_completion
        c, t = get_overall_completion()
        level_text = f"[#4a8f4a]{handle} · {c}/{t} · {extra}[/]" if extra else f"[#4a8f4a]{handle} · {c}/{t} levels[/]"
        self.query_one("#header-level").update(level_text)

    def _log(self, text: str, style: str = "#c8e6c8") -> None:
        log = self.query_one("#output-log", RichLog)
        for line in text.split("\n"):
            log.write(Text(line, style=style))

    def _log_cmd(self, cmd: str) -> None:
        self.query_one("#output-log", RichLog).write(
            Text(f"  ❯ {cmd}", style="bold #39ff14")
        )

    def on_input_submitted(self, event: Input.Submitted) -> None:
        raw = event.value.strip()
        if not raw:
            return
        event.input.clear()
        self._handle_command(raw)

    def _handle_command(self, raw: str) -> None:
        from darkeagle_labs.engine.validation_engine import parse_command

        self._log_cmd(raw)
        cmd, args = parse_command(raw)

        if cmd is None:
            return

        dispatch = {
            "help": self._cmd_help,
            "about": self._cmd_about,
            "tracks": self._cmd_tracks,
            "levels": self._cmd_levels,
            "open": self._cmd_open,
            "submit": self._cmd_submit,
            "hint": self._cmd_hint,
            "progress": self._cmd_progress,
            "badges": self._cmd_badges,
            "clear": self._cmd_clear,
            "exit": self._cmd_exit,
            "quit": self._cmd_exit,
            "reset": self._cmd_reset,
            "rename": self._cmd_rename,
        }

        if cmd in dispatch:
            dispatch[cmd](args)
        else:
            # Check secret commands
            from darkeagle_labs.engine.secret_engine import handle_secret_command
            was_secret, msg = handle_secret_command(cmd)
            if was_secret:
                if msg:
                    self._log(msg, style="#ff00ff")
                    # Check for automatic badge updates
                    self._post_action_checks()
            else:
                self._log(
                    f"Unknown command: '{cmd}'. Type 'help' for command list.",
                    style="#ff4444"
                )

    def _cmd_help(self, args: str) -> None:
        help_text = (
            "[bold #39ff14]COMMAND REFERENCE[/]\n"
            "[#2a5a2a]═══════════════════════════════════════[/]\n"
            "  [bold]help[/]              this reference\n"
            "  [bold]about[/]             about this system\n"
            "  [bold]tracks[/]            list all tracks\n"
            "  [bold]levels [track][/]    list levels (optional track filter)\n"
            "  [bold]open [n][/]          open level by number (1-40) or ID\n"
            "  [bold]submit <answer>[/]   submit answer for current open level\n"
            "  [bold]hint [n][/]          show hint n for current level\n"
            "  [bold]progress[/]          full progress dashboard\n"
            "  [bold]badges[/]            earned badge display\n"
            "  [bold]rename <handle>[/]   change your operator handle\n"
            "  [bold]clear[/]             clear output log\n"
            "  [bold]exit[/]              end session\n"
            "[#2a5a2a]───────────────────────────────────────[/]\n"
            "[#4a8f4a]// Additional commands may exist. Operators who look, find.[/]\n"
        )
        self._log(help_text)

    def _cmd_about(self, args: str) -> None:
        about_text = (
            "[bold #39ff14]DARKEAGLE LABS — INTELLIGENCE TERMINAL[/]\n"
            "[#2a5a2a]═════════════════════════════════════════[/]\n"
            "Version: 1.0.0\n"
            "Architecture: Local-first · Offline · SQLite\n"
            "Tracks: 4  Levels: 40  Secret Levels: 6\n"
            "\n"
            "DarkEagle Labs is an offline AI training platform.\n"
            "No internet required. No accounts. No telemetry.\n"
            "Progress stored in local SQLite database.\n"
            "\n"
            "All curriculum content runs locally.\n"
            "Validation runs locally.\n"
            "You own your data.\n"
            "[#2a5a2a]─────────────────────────────────────────[/]\n"
            "[#4a8f4a]// DarkEagle Labs — Eyes Only[/]\n"
        )
        self._log(about_text)

    def _cmd_tracks(self, args: str) -> None:
        from darkeagle_labs.engine.level_engine import get_track_completion
        from darkeagle_labs.utils.helpers import progress_bar, percentage

        lines = ["[bold #39ff14]TRACK OVERVIEW[/]",
                 "[#2a5a2a]═══════════════════════════════════════════[/]"]

        track_data = [
            ("FOUNDATIONS", "1–10", "Core AI/ML mechanics, prompting fundamentals"),
            ("OPERATOR", "11–20", "Production AI engineering and system design"),
            ("ADVERSARIAL", "21–30", "Attack analysis, jailbreaks, red team methods"),
            ("INTELLIGENCE", "31–40", "AI-assisted intelligence workflows"),
        ]
        track_colors = {
            "FOUNDATIONS": "#00cc44",
            "OPERATOR": "#00aaff",
            "ADVERSARIAL": "#ff4444",
            "INTELLIGENCE": "#ffaa00",
        }
        for track, levels_range, desc in track_data:
            c, t = get_track_completion(track)
            bar = progress_bar(c, t, 12)
            pct = percentage(c, t)
            tc = track_colors[track]
            lines.append(
                f"  [{tc}]{track:<14}[/] Levels {levels_range}  [{bar}] {c}/{t} ({pct}%)"
            )
            lines.append(f"    [#4a8f4a]{desc}[/]")
            lines.append("")

        lines.append("[#4a8f4a]// Use 'levels <TRACK>' to see individual levels[/]")
        self._log("\n".join(lines))

    def _cmd_levels(self, args: str) -> None:
        from darkeagle_labs.engine.level_engine import format_level_list

        track_filter = args.strip().upper() if args.strip() else None
        if track_filter and track_filter not in ["FOUNDATIONS", "OPERATOR", "ADVERSARIAL", "INTELLIGENCE"]:
            self._log(f"Unknown track: {track_filter}. Use: FOUNDATIONS, OPERATOR, ADVERSARIAL, INTELLIGENCE", style="#ff4444")
            return

        output = format_level_list(track_filter)
        self._log(f"[bold #39ff14]LEVEL REGISTRY[/]\n[#2a5a2a]═══════════[/]\n" + output)
        self._log("[#4a8f4a]// ✓ = complete  ○ = pending  · basic ◦ intermediate ● advanced ◆ expert[/]")

    def _cmd_open(self, args: str) -> None:
        from darkeagle_labs.engine.level_engine import (
            get_level, get_level_by_number, get_secret_level
        )
        from darkeagle_labs.engine.secret_engine import (
            is_secret_level_id, can_access_secret
        )
        import darkeagle_labs.db as db

        if not args.strip():
            self._log("Usage: open [level number or ID]  Example: open 1  or  open L05", style="#ffaa00")
            return

        arg = args.strip()
        level = None

        # Try numeric
        if arg.isdigit():
            n = int(arg)
            level = get_level_by_number(n)
            if not level:
                self._log(f"Level {n} not found. Levels range from 1–40.", style="#ff4444")
                return
        elif arg.upper().startswith("S"):
            # Secret level
            secret_id = arg.upper()
            ok, reason = can_access_secret(secret_id)
            if not ok:
                self._log(f"ACCESS DENIED: {reason}", style="#ff4444")
                return
            secret = get_secret_level(secret_id)
            if not secret:
                self._log(f"Secret level {secret_id} not found.", style="#ff4444")
                return
            self._current_level_id = secret_id
            self._hint_index = 0
            attempts = db.get_attempt_count(secret_id)
            is_completed = db.is_level_completed(secret_id)
            self._show_level_in_panel(secret, is_completed, attempts)
            self._update_header(f"SECRET:{secret_id}")
            self._log(f"[bold #ff00ff]SECRET LEVEL {secret_id} LOADED: {secret.title}[/]")
            return
        else:
            # Try as level ID
            level_id = arg.upper()
            if not level_id.startswith("L"):
                level_id = "L" + level_id
            level = get_level(level_id)
            if not level:
                self._log(f"Level '{arg}' not found.", style="#ff4444")
                return

        self._current_level_id = level.id
        self._hint_index = 0
        attempts = db.get_attempt_count(level.id)
        is_completed = db.is_level_completed(level.id)
        self._show_level_in_panel(level, is_completed, attempts)
        self._update_header(f"Level {level.number:02d}: {level.title}")
        self._log(f"Level {level.number:02d} loaded: [bold]{level.title}[/] [{level.track}]")

    def _show_level_in_panel(self, level, is_completed: bool, attempt_count: int) -> None:
        """Render a level into the mission panel."""
        track_colors = {
            "FOUNDATIONS": "#00cc44",
            "OPERATOR": "#00aaff",
            "ADVERSARIAL": "#ff4444",
            "INTELLIGENCE": "#ffaa00",
        }
        diff_colors = {
            "BASIC": "#39ff14",
            "INTERMEDIATE": "#ffaa00",
            "ADVANCED": "#ff6600",
            "EXPERT": "#ff2222",
        }

        is_secret = not hasattr(level, 'number') or level.id.startswith("S")
        tc = track_colors.get(getattr(level, 'track', 'SECRET'), "#ff00ff")
        dc = diff_colors.get(getattr(level, 'difficulty', 'EXPERT'), "#ffffff")
        status = "[bold #39ff14]✓ COMPLETED[/]" if is_completed else "[#555555]○ PENDING[/]"
        num_str = f"{level.number:02d}" if hasattr(level, 'number') and not is_secret else level.id
        prefix = "[bold #ff00ff]◈ SECRET[/] " if level.id.startswith("S") else ""

        content = (
            f"[bold {tc}]{'═' * 56}[/]\n"
            f"{prefix}[bold {tc}]LEVEL {num_str}  ·  {level.title.upper()}[/]\n"
            f"[bold {tc}]{'═' * 56}[/]\n"
        )

        if hasattr(level, 'track'):
            content += (
                f"[#4a8f4a]Track:[/] [{tc}]{level.track}[/]   "
                f"[#4a8f4a]Diff:[/] [{dc}]{level.difficulty}[/]   "
                f"[#4a8f4a]XP:[/] [bold #ffaa00]{level.xp}[/]   {status}\n"
            )
        else:
            content += f"[#4a8f4a]XP:[/] [bold #ffaa00]{level.xp}[/]   {status}\n"

        content += (
            f"[#2a5a2a]{'─' * 56}[/]\n\n"
            f"[bold #39ff14]MISSION BRIEFING[/]\n"
            f"[#c8e6c8]{level.briefing}[/]\n\n"
            f"[bold #39ff14]OBJECTIVE[/]\n"
            f"[#7fff7f]{level.objective}[/]\n\n"
            f"[bold #39ff14]INSTRUCTIONS[/]\n"
            f"[#e0f0e0]{level.instructions}[/]\n\n"
            f"[bold #ffaa00]ANSWER FORMAT[/]\n"
            f"[#ffdd88]{level.answer_format}[/]\n\n"
            f"[#2a5a2a]{'─' * 56}[/]\n"
            f"[#4a8f4a]Hints: {len(level.hints)} available   Attempts: {attempt_count}[/]\n"
            f"[#2a5a2a]submit <your answer>  ·  hint [n]  ·  open [n] to navigate[/]\n"
        )
        self.query_one("#mission-panel").update(content)

    def _cmd_submit(self, args: str) -> None:
        from darkeagle_labs.engine.validation_engine import validate_answer
        from darkeagle_labs.engine.level_engine import get_level, get_secret_level
        from darkeagle_labs.engine.badge_engine import check_and_award_badges, format_new_badges
        from darkeagle_labs.engine.secret_engine import check_automatic_unlocks
        import darkeagle_labs.db as db

        if not self._current_level_id:
            self._log("No level open. Use: open [number]", style="#ffaa00")
            return

        answer = args.strip()
        if not answer:
            self._log("Usage: submit <your answer>", style="#ffaa00")
            return

        # Load level
        level_id = self._current_level_id
        if level_id.startswith("S"):
            level = get_secret_level(level_id)
        else:
            level = get_level(level_id)

        if not level:
            self._log("Current level not found.", style="#ff4444")
            return

        # Check if already completed
        if db.is_level_completed(level_id):
            self._log(
                "Level already completed. Navigate to a new level with: open [n]",
                style="#ffaa00"
            )
            return

        # Record attempt
        attempt_count = db.record_attempt(level_id, answer, False)

        # Validate
        result = validate_answer(level, answer)

        if result.success:
            hints_used = db.get_hints_used_for_level(level_id)
            db.complete_level(level_id, attempt_count, hints_used, level.xp)

            self._log(
                f"\n[bold #39ff14]{'═' * 50}[/]\n"
                f"[bold #39ff14]MISSION COMPLETE — {level.title.upper()}[/]\n"
                f"[bold #39ff14]{'═' * 50}[/]"
            )
            self._log(f"[bold #ffaa00]XP EARNED: +{level.xp}[/]")
            self._log(f"[#7fff7f]{level.completion_message}[/]")
            self._log(f"[#4a8f4a]Score: {result.score:.0%}  |  {result.feedback}[/]")

            # Check badges
            new_badges = check_and_award_badges()
            if new_badges:
                from darkeagle_labs.models import BADGE_MAP
                for bid in new_badges:
                    badge = BADGE_MAP.get(bid)
                    if badge:
                        self._log(
                            f"\n[bold #ffaa00]╔═ BADGE UNLOCKED ═╗[/]\n"
                            f"[bold #ffaa00]  {badge.icon} {badge.name}[/]\n"
                            f"[#ffdd88]  {badge.description}[/]\n"
                            f"[bold #ffaa00]╚══════════════════╝[/]"
                        )

            # Check automatic secret unlocks
            new_secrets = check_automatic_unlocks()
            for sid in new_secrets:
                from darkeagle_labs.content.secrets import SECRET_MAP
                s = SECRET_MAP.get(sid)
                if s:
                    self._log(
                        f"\n[bold #ff00ff]{'─' * 40}[/]\n"
                        f"[bold #ff00ff]SECRET SECTOR UNLOCKED: {s.title}[/]\n"
                        f"[#ff88ff]{s.unlock_description}[/]\n"
                        f"[#ff88ff]Use: open {sid}[/]\n"
                        f"[bold #ff00ff]{'─' * 40}[/]"
                    )

            self._refresh_progress()
            self._update_header(f"✓ Level {getattr(level, 'number', level.id)}: {level.title}")

            # Update panel to show completed
            if level_id.startswith("S"):
                pass
            else:
                from darkeagle_labs.engine.level_engine import get_level
                lvl = get_level(level_id)
                if lvl:
                    self._show_level_in_panel(lvl, True, attempt_count)

        else:
            self._log(
                f"[bold #ff4444]ANSWER REJECTED[/] — Attempt #{attempt_count}\n"
                f"[#ff8888]{result.feedback}[/]",
                style="#ff4444"
            )
            if attempt_count >= 3 and not db.get_hints_used_for_level(level_id):
                self._log(
                    "[#ffaa00]Struggling? Try: hint 1[/]",
                    style="#ffaa00"
                )

    def _cmd_hint(self, args: str) -> None:
        from darkeagle_labs.engine.level_engine import get_hint, get_available_hints
        import darkeagle_labs.db as db

        if not self._current_level_id:
            self._log("No level open. Use: open [number]", style="#ffaa00")
            return

        level_id = self._current_level_id

        # Determine which hint
        if args.strip().isdigit():
            hint_num = int(args.strip())
        else:
            hint_num = self._hint_index + 1

        total_hints = get_available_hints(level_id)
        if hint_num < 1 or hint_num > total_hints:
            self._log(
                f"Hint {hint_num} not available. This level has {total_hints} hint(s).",
                style="#ffaa00"
            )
            return

        hint_text = get_hint(level_id, hint_num)
        if hint_text:
            self._hint_index = hint_num
            self._log(
                f"[bold #ffaa00]HINT {hint_num}/{total_hints}[/]\n"
                f"[#ffdd88]{hint_text}[/]"
            )
            self._refresh_progress()
        else:
            self._log("Hint not available.", style="#ffaa00")

    def _cmd_progress(self, args: str) -> None:
        import darkeagle_labs.db as db
        from darkeagle_labs.engine.level_engine import (
            get_overall_completion, get_track_completion
        )
        from darkeagle_labs.utils.helpers import progress_bar, percentage, format_xp
        from darkeagle_labs.models import TRACKS

        profile = db.get_profile()
        if not profile:
            return

        stats = db.get_stats()
        completed, total = get_overall_completion()
        pct = percentage(completed, total)
        bar = progress_bar(completed, total, 30)
        handle = profile.get("handle", "UNKNOWN")

        lines = [
            "[bold #39ff14]PROGRESS DASHBOARD[/]",
            "[#2a5a2a]═══════════════════════════════════════════[/]",
            f"  [#7fff7f]Operator:[/]  [bold]{handle}[/]",
            f"  [#7fff7f]XP:[/]        [bold #ffaa00]{format_xp(stats.get('xp', 0))}[/]",
            f"  [#7fff7f]Complete:[/]  {completed}/{total} ({pct}%)",
            f"  [#1a6b1a][{bar}][/]",
            "",
            "[bold #39ff14]TRACKS[/]",
        ]

        for track in TRACKS:
            c, t = get_track_completion(track)
            tbar = progress_bar(c, t, 14)
            p = percentage(c, t)
            lines.append(
                f"  [#7fff7f]{track:<14}[/] [{tbar}] {c}/{t} ({p}%)"
            )

        lines += [
            "",
            "[bold #39ff14]ACTIVITY[/]",
            f"  [#7fff7f]Total Attempts:[/] {stats.get('total_attempts', 0)}",
            f"  [#7fff7f]Hints Used:[/]    {stats.get('hints_used', 0)}",
            f"  [#7fff7f]Secrets Found:[/] {stats.get('unlocked_secrets', 0)}",
            f"  [#7fff7f]Badges Earned:[/] {stats.get('badges', 0)}",
        ]

        self._log("\n".join(lines))

    def _cmd_badges(self, args: str) -> None:
        from darkeagle_labs.engine.badge_engine import get_badge_display
        earned = set(db.get_badges())
        count = len(earned)
        from darkeagle_labs.models import BADGES
        total = len(BADGES)
        self._log(
            f"[bold #39ff14]BADGE REGISTRY[/] [{count}/{total} earned]\n"
            f"[#2a5a2a]════════════════════════════════[/]\n"
            + get_badge_display()
        )

    def _cmd_rename(self, args: str) -> None:
        """Rename the operator handle."""
        import darkeagle_labs.db as db
        new_handle = args.strip()
        if not new_handle:
            self._log("[#ffaa00]Usage: rename <new handle>[/]")
            return
        if len(new_handle) > 24:
            self._log("[#ffaa00]Handle too long. Max 24 characters.[/]")
            return
        import re
        if not re.match(r'^[A-Za-z0-9_\-\.]+$', new_handle):
            self._log("[#ffaa00]Invalid handle. Use letters, numbers, _ - . only.[/]")
            return
        old = db.get_profile()
        old_handle = old["handle"] if old else "unknown"
        db.update_profile_handle(new_handle)
        self._log(f"[#39ff14]// Operator handle updated: [bold]{old_handle}[/] → [bold]{new_handle}[/][/]")
        self._update_header()
        self._refresh_progress()
        # Refresh welcome panel if no level is currently open
        if self._current_level is None:
            mission = self.query_one("#mission-panel")
            mission.show_welcome(new_handle)

    def _cmd_clear(self, args: str) -> None:
        self.query_one("#output-log", RichLog).clear()

    def _cmd_exit(self, args: str) -> None:
        self._log("[#4a8f4a]// Session terminated. Stay sharp.[/]")
        import darkeagle_labs.db as db  # noqa
        self.app.exit()

    def _cmd_reset(self, args: str) -> None:
        """Reset progress — requires confirmation."""
        if args.strip().lower() == "confirm":
            import darkeagle_labs.db as db
            db.reset_all_progress()
            db.create_profile("OPERATOR")
            self._refresh_progress()
            self._show_welcome()
            self._log("[bold #ff4444]ALL PROGRESS RESET.[/] Handle reset to OPERATOR.", style="#ff4444")
        else:
            self._log(
                "[#ffaa00]WARNING: 'reset confirm' will erase ALL progress permanently.\n"
                "Type: reset confirm   to proceed. There is no undo.[/]",
                style="#ffaa00"
            )

    def _post_action_checks(self) -> None:
        """Run badge and secret checks after any action."""
        from darkeagle_labs.engine.badge_engine import check_and_award_badges
        from darkeagle_labs.engine.secret_engine import check_automatic_unlocks
        new_badges = check_and_award_badges()
        new_secrets = check_automatic_unlocks()
        self._refresh_progress()

    def action_quit_app(self) -> None:
        self.app.exit()

    def action_clear_log(self) -> None:
        self.query_one("#output-log", RichLog).clear()

    def action_focus_input(self) -> None:
        self.query_one("#command-input").focus()

    import darkeagle_labs.db as db
