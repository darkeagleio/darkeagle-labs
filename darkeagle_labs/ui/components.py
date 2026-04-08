"""
DarkEagle Labs — UI Components

Reusable Textual widgets for the DarkEagle terminal interface.
"""
from textual.widgets import Static, RichLog
from textual.app import ComposeResult
from textual.containers import Container
from rich.text import Text
from rich.panel import Panel
from rich.console import Console
from rich.style import Style
from darkeagle_labs.utils.helpers import progress_bar, percentage, format_xp
import darkeagle_labs.db as db
from darkeagle_labs.engine.level_engine import get_overall_completion, get_track_completion
from darkeagle_labs.models import TRACKS


class ProgressPanel(Static):
    """Left sidebar: operator profile and progress summary."""

    DEFAULT_CSS = """
    ProgressPanel {
        width: 28;
        height: 100%;
        background: #0d1a0d;
        border-right: solid #1a3d1a;
        padding: 1 1;
        color: #39ff14;
    }
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._handle = "UNKNOWN"

    def update_profile(self, handle: str):
        self._handle = handle
        self.refresh_display()

    def refresh_display(self):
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
            tbar = progress_bar(tc, tt, 12)
            short = track[:4]
            track_lines.append(f"[#1a6b1a]{short}[/] [{tbar}] {tc}/{tt}")

        content = (
            f"[bold #39ff14]OPERATOR[/]\n"
            f"[#7fff7f]{'─' * 22}[/]\n"
            f"[#7fff7f]Handle:[/] [bold]{handle}[/]\n"
            f"[#7fff7f]XP:[/]     [bold #ffaa00]{format_xp(xp)}[/]\n"
            f"\n"
            f"[bold #39ff14]PROGRESS[/]\n"
            f"[#7fff7f]{'─' * 22}[/]\n"
            f"[#7fff7f]Levels:[/] {completed}/{total}\n"
            f"[#7fff7f]Complete:[/][bold] {pct}%[/]\n"
            f"[#1a6b1a][{bar}][/]\n"
            f"\n"
            f"[bold #39ff14]TRACKS[/]\n"
            f"[#7fff7f]{'─' * 22}[/]\n"
            + "\n".join(track_lines) +
            f"\n\n"
            f"[bold #39ff14]STATS[/]\n"
            f"[#7fff7f]{'─' * 22}[/]\n"
            f"[#7fff7f]Secrets:[/]  [bold]{secrets}[/] found\n"
            f"[#7fff7f]Badges:[/]   [bold]{badges}[/] earned\n"
            f"[#7fff7f]Attempts:[/] {attempts}\n"
            f"[#7fff7f]Hints:[/]    {hints}\n"
        )
        self.update(content)


class MissionPanel(Static):
    """Center panel: displays current level mission content."""

    DEFAULT_CSS = """
    MissionPanel {
        height: 100%;
        background: #080f08;
        padding: 1 2;
        color: #c8e6c8;
        overflow-y: auto;
    }
    """

    def show_welcome(self, handle: str):
        completed, total = get_overall_completion()
        secrets = len(db.get_unlocked_secrets())
        badges = len(db.get_badges())

        content = (
            f"[bold #39ff14]╔══════════════════════════════════════════════════════╗[/]\n"
            f"[bold #39ff14]║   D A R K E A G L E   L A B S                       ║[/]\n"
            f"[bold #39ff14]║   INTELLIGENCE TERMINAL  //  v1.0                    ║[/]\n"
            f"[bold #39ff14]╚══════════════════════════════════════════════════════╝[/]\n"
            f"\n"
            f"[#7fff7f]Welcome back, [bold]{handle}[/].[/]\n"
            f"\n"
            f"[#4a8f4a]Progress:[/] {completed}/{total} levels · {secrets} secrets · {badges} badges\n"
            f"\n"
            f"[bold #ffaa00]QUICK COMMANDS[/]\n"
            f"[#4a8f4a]{'─' * 50}[/]\n"
            f"  [bold #39ff14]levels[/]       — view all levels and status\n"
            f"  [bold #39ff14]open [n][/]      — open level n (e.g. open 1)\n"
            f"  [bold #39ff14]submit [ans][/]  — submit your answer\n"
            f"  [bold #39ff14]hint[/]          — get a hint for current level\n"
            f"  [bold #39ff14]progress[/]      — view full progress dashboard\n"
            f"  [bold #39ff14]badges[/]        — view earned badges\n"
            f"  [bold #39ff14]tracks[/]        — view track overview\n"
            f"  [bold #39ff14]help[/]          — full command reference\n"
            f"\n"
            f"[#2a5a2a]// The system is ready. The signal is waiting.[/]\n"
        )
        self.update(content)

    def show_level(self, level, is_completed: bool = False, attempt_count: int = 0):
        """Display a level's full mission content."""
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
            "EXPERT": "#ff0000",
        }
        tc = track_colors.get(level.track, "#39ff14")
        dc = diff_colors.get(level.difficulty, "#ffffff")
        status = "[bold #39ff14]✓ COMPLETED[/]" if is_completed else "[#888888]○ PENDING[/]"

        is_secret = hasattr(level, 'unlock_command')
        prefix = "SECRET " if is_secret else ""
        level_num = getattr(level, 'number', level.id)
        level_num_str = f"[bold]{level_num:02d}[/]" if isinstance(level_num, int) else f"[bold]{level_num}[/]"

        content = (
            f"[bold {tc}]{'═' * 56}[/]\n"
            f"[bold {tc}]{prefix}LEVEL {level_num_str}  ·  {level.title.upper()}[/]\n"
            f"[bold {tc}]{'═' * 56}[/]\n"
            f"[#4a8f4a]Track:[/] [{tc}]{level.track}[/]   "
            f"[#4a8f4a]Difficulty:[/] [{dc}]{level.difficulty}[/]   "
            f"[#4a8f4a]XP:[/] [bold #ffaa00]{level.xp}[/]   "
            f"{status}\n"
            f"[#2a5a2a]{'─' * 56}[/]\n"
            f"\n"
            f"[bold #39ff14]MISSION BRIEFING[/]\n"
            f"[#c8e6c8]{level.briefing}[/]\n"
            f"\n"
            f"[bold #39ff14]OBJECTIVE[/]\n"
            f"[#7fff7f]{level.objective}[/]\n"
            f"\n"
            f"[bold #39ff14]INSTRUCTIONS[/]\n"
            f"[#e0f0e0]{level.instructions}[/]\n"
            f"\n"
            f"[bold #ffaa00]ANSWER FORMAT[/]\n"
            f"[#ffdd88]{level.answer_format}[/]\n"
            f"\n"
            f"[#2a5a2a]{'─' * 56}[/]\n"
            f"[#4a8f4a]Hints available:[/] {len(level.hints)}  "
            f"[#4a8f4a]Attempts:[/] {attempt_count}\n"
            f"[#2a5a2a]Use: [bold]hint[/] for assistance · [bold]submit <answer>[/] to validate[/]\n"
        )
        self.update(content)

    def show_text(self, text: str):
        """Display arbitrary formatted text."""
        self.update(text)


class OutputLog(RichLog):
    """Scrollable command output log at the bottom of the screen."""

    DEFAULT_CSS = """
    OutputLog {
        height: 10;
        background: #050f05;
        border-top: solid #1a3d1a;
        padding: 0 1;
        scrollbar-color: #1a6b1a #050f05;
    }
    """

    def log_command(self, cmd: str):
        self.write(Text(f"> {cmd}", style="bold #39ff14"))

    def log_output(self, text: str, style: str = "#c8e6c8"):
        for line in text.split("\n"):
            self.write(Text(line, style=style))

    def log_success(self, text: str):
        self.log_output(text, style="bold #39ff14")

    def log_error(self, text: str):
        self.log_output(text, style="bold #ff4444")

    def log_warning(self, text: str):
        self.log_output(text, style="bold #ffaa00")

    def log_secret(self, text: str):
        self.log_output(text, style="bold #ff00ff")

    def log_system(self, text: str):
        self.log_output(text, style="#888888")
