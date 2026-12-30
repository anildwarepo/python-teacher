"""Module 4 practice 1: Sports day leaderboard"""

from statistics import mean


def main():
    names = ["Eva", "Ana", "Finn", "Cy", "Dee", "Ben"]
    times = [14.2, 14.2, 16.8, 13.9, 15.1, 15.2]

    # zip pairs them up. The key sorts by time first, then by name for ties.
    results = sorted(zip(names, times), key=lambda result: (result[1], result[0]))
    for place, (name, time) in enumerate(results, start=1):
        print(f"{place}. {name:6} {time:.1f}")

    average = mean(times)
    print(f"Average: {average:.1f}")
    faster = [name for name, time in results if time < average]
    print("Faster than average:", ", ".join(faster))


if __name__ == "__main__":
    main()
