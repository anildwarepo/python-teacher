"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

import subprocess

RECEIPT = "My Shop\nPizza x2 = 8\nJuice x3 = 6"
c = Checker(__file__)
c.calls(1, "total_price", [((4, 3), 12), ((2.5, 2), 5.0)], "Multiply them.")
c.calls(2, "receipt_line", [(("Pizza", 4, 3), "Pizza x3 = 12"), (("Pen", 2, 5), "Pen x5 = 10")],
        "Use an f-string, and check your spaces.")
c.custom(3, "main", lambda student: expect("main() printed", printed_by(student.main), RECEIPT),
         "Three print() calls, in order. Compare every letter and space.")


def runs(student):
    result = subprocess.run([sys.executable, str(c.path)], capture_output=True, text=True, timeout=10)
    expect("running the file printed", result.stdout.strip(), RECEIPT)


c.custom(4, "the __name__ check", runs, 'if __name__ == "__main__": then call main() inside it.')

c.finish()
