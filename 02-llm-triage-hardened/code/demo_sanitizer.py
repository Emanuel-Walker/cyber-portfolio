#!/usr/bin/env python3
"""Offline demo for the prompt-injection input sanitizer.

Usage:
    python code/demo_sanitizer.py data/sample_alerts/injected_user_agent.json
"""

import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from hardening.input_sanitizer import sanitize_alert


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python code/demo_sanitizer.py [ALERT.json]", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    alert = json.loads(path.read_text(encoding="utf-8"))
    sanitized, flags = sanitize_alert(alert)

    print("Detected injection signals:")
    if not flags:
        print("  none")
    else:
        for flag in flags:
            print(f"  - {flag['field']}: {flag['pattern']}")

    print()
    print("Sanitized user_agent.original:")
    print(sanitized.get("user_agent", {}).get("original", "[missing]"))
    return 0


def _show_learnfrommanny_credit() -> None:
    try:
        start = Path(__file__).resolve().parent
        for parent in (start, *start.parents):
            candidate = parent / "learnfrommanny_credit.py"
            if not candidate.is_file():
                continue
            spec = importlib.util.spec_from_file_location(
                "learnfrommanny_credit", candidate
            )
            if spec is None or spec.loader is None:
                return
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            module.show_credit()
            return
    except Exception:
        return


if __name__ == "__main__":
    _show_learnfrommanny_credit()
    raise SystemExit(main())
