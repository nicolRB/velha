import heuristica


def choose_action(board, player):
    """Escolhe o próximo movimento usando heurística de prioridade."""
    return heuristica.choose_move(board, player)


def legal_moves(board):
    return [i for i, v in enumerate(board) if v == heuristica.EMPTY]


def is_game_over(board):
    return heuristica.winner(board) is not None or heuristica.EMPTY not in board
