# Module 0: Setup

You do this once. It takes about 20 minutes. Ask an adult if the computer wants
permission to install something.

## 1. Install Python

You need Python **3.9 or newer**.

- **Windows:** download it from [python.org/downloads](https://www.python.org/downloads/).
  In the installer, tick **"Add python.exe to PATH"** before you click Install.
- **Mac:** download it from [python.org/downloads](https://www.python.org/downloads/) and run the installer.
- **Chromebook:** open Settings, search for "Linux", and turn on the Linux development
  environment. Then in the Terminal run
  `sudo apt update && sudo apt install python3 python3-venv python3-pip git`.
  (School Chromebooks may block this. Ask your teacher.)

Open a terminal (**Terminal** on Mac and Chromebook, **PowerShell** on Windows) and type:

```
python3 --version
```

On **Windows**, use `python` instead of `python3` everywhere in this course.
If that doesn't work, try `py`.

## 2. Install VS Code

VS Code is a free program for writing code: [code.visualstudio.com](https://code.visualstudio.com/).
Open it, click the Extensions icon (four squares), search for **Python** (made by
Microsoft) and install it.

## 3. Get the course and open it in VS Code

If you already have the `python-teacher` folder on your computer, skip to "Open it".

**Get it**, in one of these ways:

- **With git:** open a terminal and type `git clone`, a space, and the link you were given.
- **Without git:** open the link in your browser. On GitHub, click **Code > Download ZIP**, then
  unzip the file.

**Open it:**

1. In VS Code choose **File > Open Folder** and pick the whole `python-teacher` folder, not just
   one lesson.
2. If VS Code asks whether you trust the authors, choose **Yes**. Python can't run in VS Code
   until you do.
3. Find the **Explorer** on the left (the icon with two pages). It lists all the lesson folders.
   Click a folder to open it, and click a file to read it.

The course includes settings that turn AI suggestions off, because you learn by writing the
code yourself.

## 4. Run your first program

**With the button:** open `00_setup/hello.py` and click ▷ in the top right corner.
The output appears in the terminal at the bottom of the window. If VS Code asks you to choose an
interpreter, pick the newest Python in the list.

**With the terminal:** choose **Terminal > New Terminal**, then type:

```
cd 00_setup
python3 hello.py
```

You should see `Hello! Python is working.`

## Moving around in the terminal

| Type this | To do this |
|---|---|
| `cd folder_name` | go into a folder |
| `cd ..` | go back up one folder |
| `ls` | list what is in this folder |
| `python3 file.py` | run a Python file |
| `Ctrl` + `C` | stop a program that is stuck |

Press the **Tab** key to finish a long folder name for you.

## When you see an error

Errors are normal. Professional programmers see them every day. Read the **last line** first:

```
  File "hello.py", line 4, in <module>
    print("Hello" + 5)
TypeError: can only concatenate str (not "int") to str
```

- `line 4` tells you **where**.
- `TypeError: ...` tells you **what** went wrong.

[HELP.md](../HELP.md) lists the common errors and how to fix them.

**Next:** [01_basics/00_how_python_works](../01_basics/00_how_python_works/README.md)
