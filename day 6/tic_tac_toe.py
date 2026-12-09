board = [[" " for _ in range(3)] for _ in range(3)]


def print_board():
    for row in board:
        print("|", end="")
        for cell in row:
            print(f"{cell} ", end="|")
        print()


def check_winner(symbol):
    for i in range(3):
        if all(board[i][j] == symbol for j in range(3)) or all(board[j][i] == symbol for j in range(3)):
            return True
    return (board[0][0] == board[1][1] == board[2][2] == symbol) or (
        board[0][2] == board[1][1] == board[2][0] == symbol
    )


print_board()
moves = 0
player = 1

while moves < 9:
    symbol = "X" if player == 1 else "O"
    print(f"Player {player} ({symbol})")
    r, c = map(int, input("Enter (row and column) number (1-3): ").split())

    if not (1 <= r <= 3 and 1 <= c <= 3):
        print("Invalid position. Enter row and column between 1 and 3.")
        continue
    if board[r - 1][c - 1] != " ":
        print("Already selected")
        continue

    board[r - 1][c - 1] = symbol
    moves += 1
    print_board()

    if check_winner(symbol):
        print(f"Player {player} wins!")
        break

    player = 2 if player == 1 else 1
else:
    print("It's a draw!")
