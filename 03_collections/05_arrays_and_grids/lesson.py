"""LESSON 3.5: Arrays and grids"""

from array import array

# --- The array module: every item must be the same type ---
temperatures = array("i", [20, 22, 19])      # "i" means whole numbers
temperatures.append(25)
print(temperatures, "average:", sum(temperatures) / len(temperatures))
try:
    temperatures.append("hot")
except TypeError as error:
    print("Arrays are strict:", error)

# --- A grid is a list of lists ---
board = [
    ["X", "O", "X"],
    [" ", "X", "O"],
    ["O", " ", "X"],
]
print(board[0][1])          # row 0, column 1
board[1][0] = "O"           # make a move

for row in board:
    print(" | ".join(row))  # join glues strings together

# --- Finding things in a grid ---
for r in range(len(board)):
    for c in range(len(board[r])):
        if board[r][c] == " ":
            print(f"Empty square at row {r}, column {c}")


# --- Making an empty grid safely ---
def make_grid(rows, columns, value):
    grid = []
    for _ in range(rows):               # _ means "I don't need this variable"
        grid.append([value] * columns)  # a brand new row every time
    return grid


grid = make_grid(2, 3, 0)
grid[0][0] = 9
print(grid)

# --- The trap ---
bad = [[0] * 3] * 2
bad[0][0] = 9
print("Oops, both rows changed:", bad)

# TRY IT 1: print the middle square of the board.
# TRY IT 2: count how many "X" are on the board.
# TRY IT 3: use make_grid to make an 8 x 8 board of "." and print it neatly.
