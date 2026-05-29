# Simple Tic-Tac-Toe (Human vs Computer)

import math

# Create board
board = []

for i in range(9):
    board.append(" ")

# Print board
def print_board():

    print()

    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")

    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")

    print(board[6], "|", board[7], "|", board[8])

    print()


# Check winner
def check_winner(b):

    # Rows
    if b[0] == b[1] == b[2] and b[0] != " ": # We are checking if the first row of the tic-tac-toe board (b[0], b[1], b[2]) contains the same non-empty symbol (either "X" for the human player or "O" for the computer). If all three cells in the first row are the same and not empty, it means that player has won the game, and we return that symbol as the winner. This check is repeated for all three rows, columns, and diagonals to determine if there is a winner in the game.
        return b[0]

    if b[3] == b[4] == b[5] and b[3] != " ": # We are checking if the second row of the tic-tac-toe board (b[3], b[4], b[5]) contains the same non-empty symbol (either "X" for the human player or "O" for the computer). If all three cells in the second row are the same and not empty, it means that player has won the game, and we return that symbol as the winner. This check is repeated for all three rows, columns, and diagonals to determine if there is a winner in the game.
        return b[3]
    
    # b[3] ! = " " is important because we want to make sure that the row is not empty, if we don't check for that then we might end up declaring a winner when the row is actually empty., but how only checking for b[3] is enough because if b[3] == b[4] == b[5], then all three cells in the row are the same, so we can just check one of them to ensure that the row is not empty.

    if b[6] == b[7] == b[8] and b[6] != " ":
        return b[6]

    # Columns
    if b[0] == b[3] == b[6] and b[0] != " ":
        return b[0]

    if b[1] == b[4] == b[7] and b[1] != " ":
        return b[1]

    if b[2] == b[5] == b[8] and b[2] != " ":
        return b[2]

    # Diagonals
    if b[0] == b[4] == b[8] and b[0] != " ":
        return b[0]

    if b[2] == b[4] == b[6] and b[2] != " ":
        return b[2]

    return None


# Check draw
def is_full(b):

    for i in b:
        if i == " ":
            return False

    return True


# Minimax
def minimax(b, is_computer):

    winner = check_winner(b)

    if winner == "O":
        return 1

    if winner == "X":
        return -1

    if is_full(b):
        return 0

    # Computer turn
    if is_computer:

        best = -math.inf

        for i in range(9):

            if b[i] == " ":

                b[i] = "O"

                score = minimax(b, False)

                b[i] = " "

                if score > best:
                    best = score

        return best

    # Human turn
    else:

        best = math.inf

        for i in range(9):

            if b[i] == " ":

                b[i] = "X"

                score = minimax(b, True)
                # After we simulate the human player's move by placing "X" in the empty cell at index i, we call the minimax function recursively to evaluate the score of that move for the computer. By passing True as the second argument, we indicate that it is now the computer's turn in the minimax algorithm, allowing it to evaluate the potential responses from the computer and determine how favorable that move is for the computer. After evaluating the score, we reset the cell back to empty (" ") to backtrack and explore other possible moves for the human player.

                b[i] = " "

                if score < best:
                    best = score

        return best


# Find best computer move
def best_move():

    best_score = -math.inf # We are initializing the best_score variable to negative infinity to ensure that any valid move found during the minimax algorithm will have a score greater than this initial value. This allows us to correctly identify the best move for the computer (playing as "O") by comparing the scores of all possible moves and selecting the one with the highest score, which indicates the most favorable outcome for the computer in terms of winning or blocking the opponent's winning moves.
    best_pos = -1 # We are initializing the best_pos variable to -1 to indicate that we have not yet found a valid move for the computer. This variable will be updated during the minimax algorithm as we evaluate each possible move on the tic-tac-toe board. If we find a move that results in a better score for the computer, we will update best_pos with the index of that move, which will ultimately allow us to determine the best move for the computer to make in order to maximize its chances of winning or blocking the opponent's winning moves.

    for i in range(9):

        if board[i] == " ":

            board[i] = "O"

            score = minimax(board, False) # We are calling the minimax function to evaluate the score of the current move (placing "O" in the empty cell at index i) for the computer. The minimax function will recursively evaluate all possible future moves for both the computer and the human player, returning a score that indicates how favorable the move is for the computer. By passing False as the second argument, we indicate that it is now the human player's turn in the minimax algorithm, allowing it to evaluate the potential responses from the human player and determine the best move for the computer based on maximizing its chances of winning or blocking the opponent's winning moves.

            board[i] = " "

            if score > best_score:

                best_score = score
                best_pos = i

    return best_pos


# Main game
print("Tic-Tac-Toe")
print("You = X")
print("Computer = O")

print()
print("Positions:")
print("0 | 1 | 2")
print("--+---+--")
print("3 | 4 | 5")
print("--+---+--")
print("6 | 7 | 8")

print_board()

while True:

    # Human move
    pos = int(input("Enter position: "))

    if board[pos] != " ":
        print("Already taken!")
        continue

    board[pos] = "X"

    print_board()

    # Human win
    if check_winner(board) == "X":
        print("You win!")
        break

    # Draw
    if is_full(board):
        print("Game Draw!")
        break

    # Computer move
    comp = best_move()

    board[comp] = "O"

    print("Computer chose:", comp)

    print_board()

    # Computer win
    if check_winner(board) == "O":
        print("Computer wins!")
        break

    # Draw
    if is_full(board):
        print("Game Draw!")
        break