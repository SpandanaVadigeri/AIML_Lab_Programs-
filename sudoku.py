def is_valid(board, row, col, num, n):
    for i in range(n):
        if board[row][i] == num:
            return False

    for i in range(n):
        if board[i][col] == num:
            return False

    size = int(n ** 0.5)
    start_row = row - row % size
    start_col = col - col % size

    for i in range(size):
        for j in range(size):
            if board[start_row + i][start_col + j] == num:
                return False

    return True


def solve(board, n):
    for row in range(n):
        for col in range(n):
            if board[row][col] == 0:
                for num in range(1, n + 1):
                    if is_valid(board, row, col, num, n):
                        board[row][col] = num
                        if solve(board, n):
                            return True
                        board[row][col] = 0
                return False
    return True


def print_board(board):
    for row in board:
        print(row)


n = 9

board = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
]

if solve(board, n):
    print_board(board)
else:
    print("No solution exists")