"""Module 3 practice 3: Theatre seats"""

ROWS = 4
SEATS = 6


def make_theatre():
    theatre = []
    for _ in range(ROWS):
        theatre.append(["."] * SEATS)       # a new list for every row
    return theatre


def show(theatre):
    print("\n   ", end="")
    for seat in range(1, SEATS + 1):
        print(f" {seat}", end="")
    print()
    for r in range(ROWS):
        print(f" {r + 1}  {' '.join(theatre[r])}")


def count_free(theatre):
    free = 0
    for row in theatre:
        free += row.count(".")
    return free


def ask_whole_number(question):
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Please type a whole number.")


def main():
    theatre = make_theatre()
    while count_free(theatre) > 0:
        show(theatre)
        print(count_free(theatre), "seats free")
        row = ask_whole_number("Row (0 to stop)? ")
        if row == 0:
            break
        seat = ask_whole_number("Seat? ")
        if not (1 <= row <= ROWS and 1 <= seat <= SEATS):
            print("That seat doesn't exist.")
        elif theatre[row - 1][seat - 1] == "X":      # people count from 1
            print("Sorry, that seat is taken.")
        else:
            theatre[row - 1][seat - 1] = "X"
            print("Booked!")
    print("Enjoy the show!")


if __name__ == "__main__":
    main()
