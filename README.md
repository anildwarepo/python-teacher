# Learn Python

A complete Python course that you can do on your own. No experience needed, and no AI helper:
the explanations, hints, answers and an automatic checker are all in this folder.

**Read the lessons online:** [anildwarepo.github.io/python-teacher](https://anildwarepo.github.io/python-teacher/)

## Start here

1. Do the [setup](00_setup/README.md) (once, about 20 minutes).
2. Start with [01_basics/00_how_python_works](01_basics/00_how_python_works/README.md).
3. Tick off each lesson in [PROGRESS.md](PROGRESS.md).

Stuck? Open [HELP.md](HELP.md). It explains every common error.

## How each lesson works

| File | What to do |
|---|---|
| `README.md` | **Read** the idea |
| `lesson.py` | **Run** the examples, then change them (look for TRY IT) |
| `exercises.py` | **Write** your own answers |
| `check.py` | **Test** your answers and get hints |
| `solutions.py` | **Compare**, after you have really tried |

### Practice at the end of each module

Each module ends with a `practice.md` file: three real-world problems, such as a ticket machine or
a music library. They describe **what** to build, but give you no code. You create your own file and
decide how to do it. Sample answers are in the module's `practice_solutions` folder.

### Doing a lesson in VS Code

1. Open the `python-teacher` folder with **File > Open Folder**.
2. In the Explorer on the left, open the lesson's folder.
3. Click `README.md`, then press `Ctrl+Shift+V` (`Cmd+Shift+V` on Mac) to see it nicely formatted.
4. Open `lesson.py` and click ▷ in the top right corner. The output appears at the bottom.
5. Open `exercises.py`, type your answers, and save with `Ctrl+S` (`Cmd+S` on Mac).
6. Open `check.py` and click ▷ to test your answers.

**Tip:** drag the `exercises.py` tab to the right side of the window to see it next to the lesson.

### Doing a lesson in a terminal

```
cd 01_basics/01_variables
python3 lesson.py
python3 check.py
```

On Windows, type `python` instead of `python3`.

To see your progress in the whole course, run `python3 check_all.py` in the main folder.

## The course

| Module | Lessons |
|---|---|
| 0. Setup | [Install Python and VS Code](00_setup/README.md) |
| 1. Basics | [How Python works, and what it's for](01_basics/00_how_python_works/README.md), [Variables](01_basics/01_variables/README.md), [Data types](01_basics/02_data_types/README.md), [Strings](01_basics/03_strings/README.md), [Operators](01_basics/04_operators/README.md), [Input and output](01_basics/05_input_output/README.md), [**Practice**](01_basics/practice.md) |
| 2. Program flow | [Making decisions with if](02_program_flow/01_if_else/README.md), [Loops](02_program_flow/02_loops/README.md), [Functions](02_program_flow/03_functions/README.md), [main() and organising a program](02_program_flow/04_main/README.md), [Errors and debugging](02_program_flow/05_errors_and_debugging/README.md), [**Practice**](02_program_flow/practice.md) |
| 3. Collections | [Lists](03_collections/01_lists/README.md), [Tuples](03_collections/02_tuples/README.md), [Dictionaries](03_collections/03_dictionaries/README.md), [Sets](03_collections/04_sets/README.md), [Arrays and grids](03_collections/05_arrays_and_grids/README.md), [Nested data](03_collections/06_nested_data/README.md), [Mutable and immutable](03_collections/07_mutable_and_immutable/README.md), [**Practice**](03_collections/practice.md) |
| 4. Useful functions | [Sorting](04_useful_functions/01_sorting/README.md), [Built-in functions](04_useful_functions/02_builtins/README.md), [Comprehensions](04_useful_functions/03_comprehensions/README.md), [lambda, map and filter](04_useful_functions/04_map_filter_lambda/README.md), [The standard library](04_useful_functions/05_standard_modules/README.md), [**Practice**](04_useful_functions/practice.md) |
| 5. Object-oriented programming | [Classes and objects](05_object_oriented/01_classes_and_objects/README.md), [Special methods](05_object_oriented/02_special_methods/README.md), [Encapsulation](05_object_oriented/03_encapsulation/README.md), [Inheritance](05_object_oriented/04_inheritance/README.md), [Polymorphism](05_object_oriented/05_polymorphism/README.md), [Enums](05_object_oriented/06_enums/README.md), [**Practice**](05_object_oriented/practice.md) |
| 6. Files and JSON | [Text files](06_files_and_json/01_text_files/README.md), [CSV files](06_files_and_json/02_csv_files/README.md), [JSON](06_files_and_json/03_json/README.md), [**Practice**](06_files_and_json/practice.md) |
| 7. SQL databases | [Your first database](07_sql_databases/01_first_database/README.md), [Asking questions with SELECT](07_sql_databases/02_queries/README.md), [Changing data](07_sql_databases/03_changing_data/README.md), [Joining tables](07_sql_databases/04_joins/README.md), [**Practice**](07_sql_databases/practice.md) |
| 8. Data frames | [NumPy arrays](08_data_frames/01_numpy_arrays/README.md), [Data frames with pandas](08_data_frames/02_pandas_basics/README.md), [Filtering, sorting and grouping](08_data_frames/03_filter_and_group/README.md), [**Practice**](08_data_frames/practice.md) |
| 9. Projects | [Quiz game](09_projects/01_quiz_game/README.md), [Library system](09_projects/02_library_system/README.md), [Grade tracker](09_projects/03_grade_tracker/README.md) |

## Tips for learning well

- **Type the code yourself.** Copying and pasting teaches your clipboard, not you.
- **Predict before you run.** Guess the output, then check. Wrong guesses teach you the most.
- **Break things on purpose.** Then read the error and fix it.
- **Try for 15 minutes** before you open the solutions.
- **A little every day** beats one long day. One lesson is about 30 to 60 minutes.

## For parents and teachers

- Only Module 8 needs extra packages (NumPy and pandas). Everything else works offline with plain Python 3.9 or newer.
- `python3 check_all.py --solutions` tests every solution, which is useful after you edit the course.
- The VS Code settings in this repo turn off AI suggestions.
- `website/build.py` turns the lessons into a website. GitHub tests the course and republishes the
  website after every push to `main`, so you only ever edit the lesson files.
