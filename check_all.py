"""See your progress through the whole course: run  python3 check_all.py"""

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(check_file, extra_arguments):
    """Run one check.py and return (correct, total), or None if it couldn't finish."""
    try:
        result = subprocess.run(
            [sys.executable, str(check_file), *extra_arguments],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            env={**os.environ, "PYTHONUTF8": "1"},
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        return None
    scores = re.findall(r"^(\d+) of (\d+) correct", result.stdout, re.MULTILINE)
    return tuple(map(int, scores[-1])) if scores else None


def main():
    sys.stdout.reconfigure(errors="replace")
    all_correct = all_total = problems = 0
    module = None
    for check_file in sorted(ROOT.glob("[0-9]*/[0-9]*/check.py")):
        lesson = check_file.parent
        if lesson.parent.name != module:
            module = lesson.parent.name
            print(f"\n{module}")
        score = check(check_file, sys.argv[1:])
        if score is None:
            problems += 1
            print(f"  ⚠️  {lesson.name}: could not finish. Run its check.py to see why.")
            continue
        correct, total = score
        all_correct += correct
        all_total += total
        mark = "✅" if correct == total else "⬜"
        print(f"  {mark} {lesson.name}: {correct}/{total}")
    print(f"\nTotal: {all_correct} of {all_total} exercises correct")
    if problems or all_correct < all_total:
        sys.exit(1)


if __name__ == "__main__":
    main()
