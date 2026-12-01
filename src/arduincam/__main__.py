"""Allow ``python -m arduincam``."""

from arduincam.main import main

if __name__ == "__main__":
    raise SystemExit(main())
