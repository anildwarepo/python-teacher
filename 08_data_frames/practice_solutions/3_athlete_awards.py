"""Module 8 practice 3: Athlete awards"""

from pathlib import Path

import pandas as pd

FOLDER = Path(__file__).parent
OUTPUT = FOLDER / "output"


def choose_award(points):
    if points >= 60:
        return "gold"
    if points >= 45:
        return "silver"
    return "bronze"


def main():
    df = pd.read_csv(FOLDER.parent / "athletes.csv")
    print("Missing points:", df[df["points"].isna()]["name"].tolist())
    df = df.dropna()

    coaches = pd.DataFrame({
        "sport": ["soccer", "chess", "swimming"],
        "coach": ["Coach Rivera", "Coach Holm", "Coach Bianchi"],
    })
    df = df.merge(coaches, on="sport")
    df["award"] = df["points"].apply(choose_award)     # runs it on every value

    best = df.loc[df.groupby("sport")["points"].idxmax()]
    print(best[["sport", "name", "points"]])

    result = df.sort_values("points", ascending=False)
    result = result[["name", "sport", "coach", "points", "award"]]
    print(result)
    OUTPUT.mkdir(exist_ok=True)
    result.to_csv(OUTPUT / "awards.csv", index=False)


if __name__ == "__main__":
    main()
