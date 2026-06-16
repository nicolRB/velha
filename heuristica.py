EMPTY = " "
PLAYER_X = "X"
PLAYER_O = "O"
LINES = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]

CORNERS = [0, 2, 6, 8]
EDGES = [1, 3, 5, 7]
CENTER = 4


def print_board(board):
    print("\n" + "---+---+---")
    for row in range(3):
        line = " | ".join(board[row * 3 : row * 3 + 3])
        print(f" {line} ")
        if row < 2:
            print("---+---+---")
    print()


def winner(board):
    for a, b, c in LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def count_two_in_line(board, player):
    count = 0
    for a, b, c in LINES:
        line = [board[a], board[b], board[c]]
        if line.count(player) == 2 and line.count(EMPTY) == 1:
            count += 1
    return count


def can_win_next(board, player):
    for move in range(9):
        if board[move] == EMPTY:
            board[move] = player
            if winner(board) == player:
                board[move] = EMPTY
                return move
            board[move] = EMPTY
    return None


def score_move(board, move, player, opponent):
    board[move] = player
    if winner(board) == player:
        board[move] = EMPTY
        return 1000

    board[move] = EMPTY
    if can_win_next(board, opponent) == move:
        return 900
    if move == CENTER:
        return 700
    if move in CORNERS:
        return 600
    if move in EDGES:
        return 500
    return 0


def best_moves(board, player):
    opponent = PLAYER_O if player == PLAYER_X else PLAYER_X
    scores = []
    for move in range(9):
        if board[move] == EMPTY:
            score = score_move(board, move, player, opponent)
            scores.append((score, move))

    scores.sort(key=lambda p: (-p[0], p[1]))
    return [move for _, move in scores]


def choose_move(board, player):
    moves = best_moves(board, player)
    return moves[0] if moves else None
