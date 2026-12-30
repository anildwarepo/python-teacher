# Lesson 1.0: How Python works, and what it's for

## What happens when you run a program?

Your computer's processor doesn't understand Python. It only follows very simple machine
instructions. The program called `python3` (or `python` on Windows) is the go-between. It's
called the **interpreter**.

When you type `python3 lesson.py`, this happens:

```
 your file              step 1               step 2                 step 3
 lesson.py   ------>    READ       ------>   TRANSLATE   ------>    RUN
 (text you wrote)       check the            turn it into           do the instructions
                        grammar              "bytecode"             one at a time
```

1. **Read.** Python reads the **whole file** and checks its grammar. A missing bracket or colon
   is a `SyntaxError`, and **nothing** runs.
2. **Translate.** Python turns your code into **bytecode**: small, simple steps such as "get
   this value" and "add these two".
3. **Run.** A part of Python called the **virtual machine** does those steps in order, starting
   at the top of your file. If something goes wrong here, the program stops at that line, but
   everything above it has already happened.

It's a bit like cooking: first you check that you can read the recipe, then you follow it step
by step. You might still find out halfway through that there are no eggs.

## Two kinds of error, at two different times

| | Grammar error | Error while running |
|---|---|---|
| Example | `print("hi"` | `print(scroe)` |
| Error name | `SyntaxError` | `NameError`, `TypeError`... |
| Found when? | Before anything runs | When Python reaches that line |
| Do earlier lines run? | No | Yes |

See it for yourself: run `crash_halfway.py`, then `cannot_start.py`, in this folder.

## Interpreted and compiled languages

In languages like C++, you usually **compile** your code into a machine program first, and run
that afterwards. Python translates and runs in one go. So Python is quick to write and test, but
a C++ program often runs faster. That's why many big games use C++ for their graphics, while
Python is popular where it matters more to build something quickly.

## Two ways to use Python

- **Run a file:** `python3 lesson.py`. The code is saved, so you can use it again.
- **The Python prompt:** type only `python3`. You'll see `>>>`. Type `2 + 3`, press Enter, and
  you get the answer straight away. It's great for quick experiments. Type `exit()` to leave.

**Curious?** Run `python3 -m dis lesson.py` to see the bytecode. You don't need to understand it!
You may also see a folder called `__pycache__`. Python keeps translated code there so that
imported files start faster. You can ignore it.

## Where is Python used in the real world?

| Area | What people do with it | Where you'll learn the skills |
|---|---|---|
| **Websites and apps** | Instagram runs a lot of its server code in Python | Functions, JSON, SQL (Modules 2, 6, 7) |
| **Artificial intelligence** | Most AI researchers train and use their models from Python | Arrays and data frames (Module 8) |
| **Science and space** | Scientists used Python tools to help make the first picture of a black hole, in 2019 | NumPy (Module 8) |
| **Films and 3D art** | The free 3D program Blender can be controlled with Python | Functions and classes (Modules 2, 5) |
| **Games** | Making your own 2D games with a library called Pygame | Loops and classes (Modules 2, 5) |
| **Sports** | Teams study player statistics to plan their tactics | Files and data frames (Modules 6, 8) |
| **Music and video** | Working out what people like, so that apps can suggest more | Dictionaries, sorting (Modules 3, 4) |
| **Medicine** | Searching health data for patterns | Data frames (Module 8) |
| **Robots and gadgets** | Controlling lights, motors and sensors with a small Raspberry Pi computer | Loops and conditions (Module 2) |
| **Boring jobs** | Renaming 500 photos or tidying a spreadsheet in seconds | Files (Module 6) |

## Which one interests you?

Choose one row and write it at the top of your `PROGRESS.md`. When you reach the projects in
Module 9, build something from that area. Here are some ideas:

- **Sports:** load your team's results from a CSV file and find the best player
- **Music:** store your playlists in a database and list your most played artist
- **Science:** record the weather every day and find the hottest week
- **Games:** build a text adventure with rooms, monsters and a high score
- **Helping at home:** a program that shares out the chores fairly

## Common mistakes

- Thinking Python can see lines that come later. It works from top to bottom.
- Forgetting to save the file. Python runs the version that is **saved**.
- Fixing the wrong error. Always start with the one that Python shows you.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [01_basics/01_variables](../../01_basics/01_variables/README.md)
