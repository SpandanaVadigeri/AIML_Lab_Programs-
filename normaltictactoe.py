board = [[" " for _ in range(3)] for _ in range(3)]
# also can be written as : board = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
# using for loop  code: 
# board = []
# for i in range(3):
#     row = []
#     for j in range(3):
#         row.append(" ")
#     board.append(row)


def print_board():
    for row in board:
        print(row)
    print()

def check_winner(p):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == p:
            return True
        if board[0][i] == board[1][i] == board[2][i] == p:
            return True

    if board[0][0] == board[1][1] == board[2][2] == p:
        return True
    if board[0][2] == board[1][1] == board[2][0] == p:
        return True

    return False

def is_full():
    for row in board:
        if " " in row:
            return False
    return True

def computer_move():
    # 1. Try to win
    for i in range(3):
        for j in range(3): # We are iterating through each cell in the 3x3 tic-tac-toe board using nested loops. The outer loop iterates over the rows (i) and the inner loop iterates over the columns (j). This allows us to check each cell on the board for potential winning moves for the computer (playing as "O"). By checking if placing an "O" in an empty cell would result in a win for the computer, we can prioritize winning moves before blocking the opponent's moves or making a random move.
            if board[i][j] == " ":
                board[i][j] = "O"
                if check_winner("O"):
                    return
                board[i][j] = " "

    # 2. Block human
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "X"
                if check_winner("X"):
                    board[i][j] = "O"
                    return
                board[i][j] = " "

    # 3. Otherwise play first empty
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                return

# Game loop
while True:
    print_board()

    # Human move
    r = int(input("Enter row (0-2): "))
    c = int(input("Enter col (0-2): "))

    if board[r][c] != " ":
        print("Invalid move!")
        continue

    board[r][c] = "X"

    if check_winner("X"):
        print_board()
        print("Human wins!")
        break

    if is_full():
        print_board()
        print("Game Draw!")
        break

    # Computer move
    computer_move()

    if check_winner("O"):
        print_board()
        print("Computer wins!")
        break

    if is_full():
        print_board()
        print("Game Draw!")
        break