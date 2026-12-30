# Lesson 8.3: Filtering, sorting and grouping

Here pandas answers real questions. If you know SQL, you already know the ideas:

| Question | SQL | pandas |
|---|---|---|
| Which rows? | `WHERE age > 13` | `df[df["age"] > 13]` |
| What order? | `ORDER BY age DESC` | `df.sort_values("age", ascending=False)` |
| How many? | `LIMIT 3` | `.head(3)` |
| For each group? | `GROUP BY sport` | `df.groupby("sport")` |
| Combine tables? | `JOIN` | `df.merge(other, on="country")` |

## Filtering

```python
df[df["points"] > 50]
df[(df["points"] > 50) & (df["sport"] == "chess")]    # & and brackets!
df[df["sport"].isin(["chess", "soccer"])]
```

## Grouping: split, calculate, combine

```python
df.groupby("sport")["points"].mean()
```

Read it as: "**for each** sport, take the points and find the mean."

## Saving

```python
df.to_csv("result.csv", index=False)     # index=False leaves out the row numbers
```

## Common mistakes

- Using `and` instead of `&`, or forgetting the brackets around each condition.
- `df.sort_values("age")` doesn't change `df`. Store the result: `df = df.sort_values("age")`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [Module 8 practice](../practice.md): build real things with what you've learned
