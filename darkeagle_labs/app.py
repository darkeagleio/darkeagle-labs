"""
DarkEagle Labs — Application Entry Point

Defines the DarkEagleApp class: Textual App with screen routing,
CSS theming, and first-run detection.
"""

import os
from textual.app import App
from textual.binding import Binding
from darkeagle_labs.ui.screens import OnboardingScreen, MainScreen


# ──────────────────────────────────────────────
#  Terminal CSS — Dark Cyber Theme
# ──────────────────────────────────────────────

APP_CSS = """
/* ── Root ───────────────────────────────────── */
Screen {
    background: #050f05;
    color: #39ff14;
}

/* ── Header ─────────────────────────────────── */
#header-bar {
    height: 1;
    background: #0d1a0d;
    color: #39ff14;
    padding: 0 2;
    border-bottom: solid #1a3a1a;
    text-style: bold;
}

/* ── Sidebar: Progress Panel ─────────────────── */
#progress-panel {
    width: 40;
    background: #0a160a;
    border-right: solid #1a3a1a;
    padding: 1 1;
    color: #7fff7f;
    overflow-y: auto;
}

#progress-panel > Static {
    color: #7fff7f;
}

/* ── Main: Mission Panel ─────────────────────── */
#mission-panel {
    background: #050f05;
    padding: 1 2;
    overflow-y: auto;
    color: #c8e6c8;
}

/* ── Output Log ──────────────────────────────── */
#output-log {
    height: 12;
    background: #030a03;
    border-top: solid #1a3a1a;
    border-bottom: solid #1a3a1a;
    padding: 0 1;
    color: #39ff14;
}

/* ── Input Bar ───────────────────────────────── */
#input-container {
    height: 3;
    background: #0d1a0d;
    padding: 0 1;
    border-top: solid #2a5a2a;
    align: left middle;
}

#prompt-label {
    color: #39ff14;
    text-style: bold;
    width: auto;
    padding: 0 1 0 0;
    margin: 1 0;
}

#cmd-input {
    background: #0d1a0d;
    color: #39ff14;
    border: none;
    height: 1;
    padding: 0 0;
    width: 1fr;
}

#cmd-input:focus {
    border: none;
    background: #0d1a0d;
}

/* ── Onboarding Screen ───────────────────────── */
#onboarding-container {
    background: #050f05;
    padding: 2 4;
    overflow-y: auto;
    align: center top;
}

#onboarding-text {
    width: 100%;
    color: #39ff14;
    margin-bottom: 1;
}

#onboarding-input-row {
    height: 3;
    background: #0d1a0d;
    padding: 0 2;
    border: solid #2a5a2a;
    align: left middle;
    margin-top: 1;
    width: 60;
}

#onboarding-prompt {
    color: #ffaa00;
    text-style: bold;
    width: auto;
    padding: 0 1 0 0;
    margin: 1 0;
}

#onboarding-handle-input {
    background: #0d1a0d;
    color: #39ff14;
    border: none;
    height: 1;
    width: 1fr;
}

#onboarding-handle-input:focus {
    border: none;
}

/* ── Footer ──────────────────────────────────── */
Footer {
    background: #0d1a0d;
    color: #39ff14;
}

/* ── Scrollbars ──────────────────────────────── */
ScrollableContainer > ScrollBar {
    background: #0d1a0d;
    color: #2a5a2a;
}
"""


# ──────────────────────────────────────────────
#  DarkEagle App
# ──────────────────────────────────────────────

class DarkEagleApp(App):
    """
    DarkEagle Labs — Intelligence Terminal

    The top-level Textual application.  Manages screen routing
    between OnboardingScreen (first run) and MainScreen (normal use).
    """

    TITLE = "DarkEagle Labs // Intelligence Terminal"
    CSS = APP_CSS
    ENABLE_COMMAND_PALETTE = False

    BINDINGS = [
        Binding("ctrl+c", "quit_app", "Quit", show=True),
        Binding("ctrl+l", "clear_log", "Clear Log", show=False),
        Binding("ctrl+i", "focus_input", "Focus Input", show=False),
    ]

    # Named screen registry
    SCREENS = {
        "onboarding": OnboardingScreen,
        "main": MainScreen,
    }

    # ── Lifecycle ────────────────────────────────

    def on_mount(self) -> None:
        """Boot sequence: choose screen based on profile existence."""
        import darkeagle_labs.db as db

        profile = db.get_profile()
        if profile is None:
            # First run — go through onboarding
            self.push_screen("onboarding")
        else:
            # Returning operator — go straight to main terminal
            self.push_screen("main")

    # ── Actions ──────────────────────────────────

    def action_quit_app(self) -> None:
        """Graceful exit."""
        self.exit()

    def action_clear_log(self) -> None:
        """Delegate clear to current screen if it's MainScreen."""
        try:
            screen = self.screen
            if hasattr(screen, "action_clear_log"):
                screen.action_clear_log()
        except Exception:
            pass

    def action_focus_input(self) -> None:
        """Delegate input focus to current screen."""
        try:
            screen = self.screen
            if hasattr(screen, "action_focus_input"):
                screen.action_focus_input()
        except Exception:
            pass
