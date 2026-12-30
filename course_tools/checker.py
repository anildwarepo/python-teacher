"""The answer checker used by every check.py file.

You do not need to understand this file to use the course. By the end of
Module 5 you will be able to read most of it, so come back and have a look!
"""

import builtins
import contextlib
import copy
import importlib.util
import io
import math
import sys
import traceback
from pathlib import Path

sys.dont_write_bytecode = True  # do not leave __pycache__ folders around

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(errors="replace")  # old terminals may lack emoji


class WrongAnswer(Exception):
    """Raised when an answer runs but gives the wrong result."""


def same(actual, expected):
    """Compare two values, allowing tiny rounding differences in decimals."""
    if type(actual).__module__ == "numpy" and hasattr(actual, "tolist"):
        actual = actual.tolist()
    if isinstance(actual, bool) != isinstance(expected, bool):
        return False  # Python treats True as 1, but we want the right type
    if isinstance(expected, float) and isinstance(actual, (int, float)):
        return math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9)
    if isinstance(expected, (list, tuple)):
        return (
            type(actual) is type(expected)
            and len(actual) == len(expected)
            and all(same(a, e) for a, e in zip(actual, expected))
        )
    if isinstance(expected, dict):
        return (
            isinstance(actual, dict)
            and actual.keys() == expected.keys()
            and all(same(actual[key], expected[key]) for key in expected)
        )
    return bool(actual == expected)


def expect(label, actual, expected):
    """Raise WrongAnswer with a helpful message if actual is not expected."""
    if not same(actual, expected):
        message = f"{label}\n   Expected: {expected!r}\n   You got:  {actual!r}"
        if actual is None:
            message += (
                "\n   None means nothing was returned. Not started yet? That's fine!"
                "\n   If you did start, check for a missing 'return'."
            )
        raise WrongAnswer(message)


def printed_by(function, *args):
    """Run a function and return the text it printed."""
    screen = io.StringIO()
    with contextlib.redirect_stdout(screen):
        function(*args)
    return screen.getvalue().strip()


def _no_input(prompt=""):
    raise RuntimeError("the checker can't type for you, so don't use input() here")


class Checker:
    def __init__(self, check_file, needs=()):
        self.folder = Path(check_file).resolve().parent
        solutions = "--solutions" in sys.argv
        self.path = self.folder / ("solutions.py" if solutions else "exercises.py")
        self.total = 0
        self.correct = 0
        for package in needs:
            if importlib.util.find_spec(package) is None:
                self._stop(
                    f"This lesson needs the '{package}' package.\n"
                    "   Follow the install steps in 08_data_frames/README.md."
                )
        builtins.input = _no_input
        self.student = self._load()

    # ----- loading the student's file -----

    def _stop(self, message):
        print(f"❌ {message}")
        sys.exit(1)

    def _load(self):
        spec = importlib.util.spec_from_file_location(self.path.stem, self.path)
        module = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(module)
        except SyntaxError as error:
            self._stop(
                f"Python can't read {self.path.name} yet.\n"
                f"   Line {error.lineno}: {(error.text or '').strip()}\n"
                f"   {type(error).__name__}: {error.msg}\n"
                "   Look at that line AND the line above it. Check for a missing\n"
                "   colon, quote or bracket, and check your indentation."
            )
        except KeyboardInterrupt:
            self._stop("Stopped. Is there a loop that never ends?")
        except (Exception, SystemExit) as error:
            self._stop(
                f"{self.path.name} crashed before it could be checked.\n"
                + self._describe(error)
            )
        return module

    def _describe(self, error):
        lines = [
            frame
            for frame in traceback.extract_tb(error.__traceback__)
            if Path(frame.filename) == self.path
        ]
        where = f"   Line {lines[-1].lineno}: {lines[-1].line}\n" if lines else ""
        return (
            f"{where}   {type(error).__name__}: {error}\n"
            "   HELP.md explains what each kind of error means."
        )

    # ----- the three kinds of check -----

    def value(self, number, name, expected, hint):
        """Check that a variable holds the expected value."""

        def test(student):
            if not hasattr(student, name):
                raise WrongAnswer(f"I can't find a variable called {name}")
            actual = getattr(student, name)
            if actual is None:
                raise WrongAnswer(f"{name} is still None (not started yet)")
            expect(name, actual, expected)

        self.custom(number, name, test, hint)

    def calls(self, number, name, cases, hint):
        """Call a function with each set of arguments and check the results."""

        def test(student):
            function = getattr(student, name, None)
            if not callable(function):
                raise WrongAnswer(f"I can't find a function called {name}")
            for arguments, expected in cases:
                shown = ", ".join(repr(argument) for argument in arguments)
                try:
                    actual = function(*copy.deepcopy(arguments))
                except Exception as error:
                    error.label = f"{name}({shown})"
                    raise
                expect(f"{name}({shown})", actual, expected)

        self.custom(number, name, test, hint)

    def custom(self, number, title, test, hint):
        """Run any test function. It should raise an error if something is wrong."""
        self.total += 1
        try:
            test(self.student)
        except WrongAnswer as problem:
            print(f"❌ Exercise {number}: {problem}")
        except KeyboardInterrupt:
            print(f"❌ Exercise {number}: {title}\n   Stopped. Is there a loop that never ends?")
        except (Exception, SystemExit) as error:
            print(f"❌ Exercise {number}: {getattr(error, 'label', title)} crashed")
            print(self._describe(error))
        else:
            self.correct += 1
            print(f"✅ Exercise {number}: {title}")
            return
        print(f"   Think about: {hint}\n")

    # ----- the summary -----

    def finish(self):
        print(f"\n{self.correct} of {self.total} correct.", end=" ")
        if self.correct < self.total:
            print("Keep going!")
            sys.exit(1)
        print(f"Great work! Next: {self._next_lesson()}")

    def _next_lesson(self):
        root = self.folder.parents[1]
        lessons = sorted(path.parent for path in root.glob("[0-9]*/[0-9]*/check.py"))
        position = lessons.index(self.folder) + 1
        if position == len(lessons) or lessons[position].parent != self.folder.parent:
            return f"{self.folder.parent.name}/practice.md"
        return lessons[position].relative_to(root).as_posix()
