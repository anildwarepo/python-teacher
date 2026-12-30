# Module 8 setup: installing NumPy and pandas

This is the only module that needs extra packages. We put them in a **virtual environment**:
a private box of packages just for this course.

Open a terminal in the main `python-teacher` folder. You need to be online for step 2.

**Mac or Chromebook**

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

**Windows (PowerShell)**

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Using it

- **In VS Code:** press `Ctrl+Shift+P` (`Cmd+Shift+P` on Mac), type **Python: Select Interpreter**,
  and choose the one that says `.venv`. The ▷ button now uses it.
- **In a Mac or Chromebook terminal:** run `source .venv/bin/activate` each time you open a new
  terminal. You'll see `(.venv)` at the start of the line.
- **In a Windows terminal:** run `.venv\Scripts\activate`. If Windows says that running scripts is
  disabled, use the VS Code button instead.

## Check that it worked

```
python -c "import pandas; print(pandas.__version__)"
```

A version number means you're ready. `ModuleNotFoundError` means that you're using a different
Python: do the "Using it" step again.

**Next:** [01_numpy_arrays](01_numpy_arrays/README.md)
