"""Lab 8, Exercise 1: Solve Sudoku using logic (constraint-based backtracking)."""

grid = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


def candidates(board, row, col):
    used = set(board[row])
    used |= {board[r][col] for r in range(9)}
    box_r, box_c = (row // 3) * 3, (col // 3) * 3
    used |= {board[r][c] for r in range(box_r, box_r + 3)
             for c in range(box_c, box_c + 3)}
    return [n for n in range(1, 10) if n not in used]


def solve(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for n in candidates(board, row, col):
                    board[row][col] = n
                    if solve(board):
                        return True
                    board[row][col] = 0
                return False
    return True


if solve(grid):
    for row in grid:
        print(row)
else:
    print("No solution exists")
