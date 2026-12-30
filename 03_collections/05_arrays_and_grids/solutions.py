"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: row first, then column.
def get_cell(grid, row, column):
    return grid[row][column]


# Exercise 2: sum() handles each row for us.
def grid_total(grid):
    total = 0
    for row in grid:
        total += sum(row)
    return total


# Exercise 3
def count_in_grid(grid, value):
    count = 0
    for row in grid:
        for cell in row:
            if cell == value:
                count += 1
    return count


# Exercise 4: take the same position from every row.
def get_column(grid, column):
    values = []
    for row in grid:
        values.append(row[column])
    return values


# Exercise 5: get_column lets us treat columns just like rows.
def has_won(board, player):
    winning_line = [player, player, player]
    for i in range(3):
        if board[i] == winning_line:
            return True
        if get_column(board, i) == winning_line:
            return True
    # The extra part: both diagonals
    if [board[0][0], board[1][1], board[2][2]] == winning_line:
        return True
    if [board[0][2], board[1][1], board[2][0]] == winning_line:
        return True
    return False
