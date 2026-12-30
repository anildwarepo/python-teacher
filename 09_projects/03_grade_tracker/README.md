# Project 3: Grade tracker

Build a program that stores students and grades in a SQL database, shows reports, and exports
them to a CSV file for a spreadsheet.

```
1. Add student  2. Add grade  3. Report  4. Export CSV  5. Quit
Choose: 3
Name         Grades  Average
Ana               3     91.7
Ben               2     78.5
Cy                0        -
```

## The database

```
students                grades
id | name (unique)      id | student_id | subject | score
```

## What to build

1. The `GradeBook` class. It owns the connection, and **all** the SQL lives in it.
2. `add_student` and `add_grade`, with checks: scores from 0 to 100, and real students only
3. `report`: a `LEFT JOIN` with `COUNT` and `AVG`, best average first
4. `export_csv`: write the report to a file
5. The menu

Keeping the SQL in a class and the `input` and `print` in the menu is called **separating
concerns**. It makes both parts easier to change and test.

## You're finished when

- [ ] students with no grades still appear in the report
- [ ] adding the same student twice shows a message, not a crash
- [ ] a score of 150, or of `abc`, is refused
- [ ] the data is still there after you restart
- [ ] the CSV file opens in a spreadsheet

## Make it yours

- Show the averages for each subject
- Turn averages into letter grades
- Load the exported CSV with pandas and find the best student
- Add a menu choice to delete a student (what should happen to their grades?)
