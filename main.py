"""
DarkEagle Labs — Main Entry Point

Usage:
    python main.py
    ./darkeagle          (if packaged with PyInstaller)
"""

import sys
import os


def _ensure_data_dir() -> None:
    """Ensure the local data directory exists before anything else."""
    base = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base, "darkeagle_labs", "data")
    os.makedirs(data_dir, exist_ok=True)


def _check_python_version() -> None:
    """Enforce Python 3.10+."""
    if sys.version_info < (3, 10):
        print(
            "\n[DarkEagle Labs] ERROR: Python 3.10 or higher is required.\n"
            f"  You are running Python {sys.version_info.major}.{sys.version_info.minor}.\n"
            "  Please upgrade: https://python.org/downloads\n"
        )
        sys.exit(1)


def _check_textual() -> None:
    """Friendly error if Textual isn't installed."""
    try:
        import textual  # noqa: F401
    except ImportError:
        print(
            "\n[DarkEagle Labs] ERROR: Textual is not installed.\n"
            "  Run:  pip install -r requirements.txt\n"
        )
        sys.exit(1)


def main() -> None:
    """Bootstrap and launch the DarkEagle Labs terminal."""
    _check_python_version()
    _check_textual()
    _ensure_data_dir()

    # Initialise the SQLite database (no-op if already exists)
    from darkeagle_labs.db import init_db
    init_db()

    # Launch the Textual app
    from darkeagle_labs.app import DarkEagleApp
    app = DarkEagleApp()
    app.run()


if __name__ == "__main__":
    main()
