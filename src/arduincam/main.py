"""Application entry point (placeholder until the GUI exists, see ROADMAP phase 2)."""

import sys

from arduincam import __version__


def main(argv: list[str] | None = None) -> int:
    """Run ArduinCam and return the process exit code."""
    args = sys.argv[1:] if argv is None else argv
    if "--version" in args:
        print(f"ArduinCam {__version__}")
        return 0
    print(f"ArduinCam {__version__}: la interfaz gráfica aún no está implementada.")
    return 0
