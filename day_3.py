# day 3 50 + minutes

from helper import *

# part 1

# file = read_line("test.txt")
file = read_line("day_3.txt")

board = []
current_row = []

count = 0
current_base = (0, 0)

for line in file:
    for char in line:
        current_row.append(char)
    current_row.pop()
    board.append(current_row)
    current_row = []


total_rows = len(board)
total_columns = len(board[0])

for row in range(total_rows - 1):
    for column in range(total_columns - 1):
        if board[row][column] == "#":
            current_base = (row, column)
            for offset in range(len(board[row]) - current_base[1] - 1 ):
                offset += 1
                if board[current_base[0]][current_base[1] + offset] == "#":
                    if current_base[0] + offset < total_rows:
                        if board[current_base[0] + offset][current_base[1]] == "#":
                            if board[current_base[0] + offset][current_base[1]+ offset] == "#":
                                count += 1

print(count)

# part 2




