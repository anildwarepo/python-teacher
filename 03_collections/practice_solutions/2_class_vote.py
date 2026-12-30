"""Module 3 practice 2: Class vote"""


def count_votes(votes):
    """Count the first vote from each person."""
    voted = set()
    counts = {}
    for name, place in votes:
        if name in voted:
            print(f"Ignored an extra vote from {name}")
            continue
        voted.add(name)
        counts[place] = counts.get(place, 0) + 1
    return counts


def find_winner(counts):
    winner = None
    most = 0
    for place, count in counts.items():
        if count > most:
            winner = place
            most = count
    return winner


def main():
    votes = [
        ("Ana", "zoo"), ("Ben", "beach"), ("Cy", "zoo"), ("Ana", "beach"),
        ("Dee", "museum"), ("Eva", "zoo"), ("Ben", "beach"), ("Finn", "beach"),
    ]
    counts = count_votes(votes)
    total = sum(counts.values())
    for place, count in counts.items():
        print(f"{place}: {count} votes ({count / total * 100:.0f}%)")
    print("The winner is:", find_winner(counts))


if __name__ == "__main__":
    main()
