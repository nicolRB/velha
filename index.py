import pygame
import heuristica
import busca

CELL_SIZE = 135
BOARD_SIZE = CELL_SIZE * 3
WINDOW_HEIGHT = BOARD_SIZE + 80
WINDOW_WIDTH = BOARD_SIZE
LINE_COLOR = (0, 0, 0)
BG_COLOR = (255, 255, 255)
X_COLOR = (200, 0, 0)
O_COLOR = (0, 0, 200)
STATUS_COLOR = (50, 50, 50)
LINE_WIDTH = 6


def draw_board(screen, board, font, status_text):
    screen.fill(BG_COLOR)

    for i in range(1, 3):
        pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, BOARD_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (BOARD_SIZE, i * CELL_SIZE), LINE_WIDTH)

    for idx, value in enumerate(board):
        row = idx // 3
        col = idx % 3
        center_x = col * CELL_SIZE + CELL_SIZE // 2
        center_y = row * CELL_SIZE + CELL_SIZE // 2
        if value == heuristica.PLAYER_X:
            offset = 30
            pygame.draw.line(screen, X_COLOR, (center_x - offset, center_y - offset), (center_x + offset, center_y + offset), LINE_WIDTH)
            pygame.draw.line(screen, X_COLOR, (center_x - offset, center_y + offset), (center_x + offset, center_y - offset), LINE_WIDTH)
        elif value == heuristica.PLAYER_O:
            pygame.draw.circle(screen, O_COLOR, (center_x, center_y), 36, LINE_WIDTH)

    status_surface = font.render(status_text, True, STATUS_COLOR)
    status_rect = status_surface.get_rect(center=(BOARD_SIZE // 2, BOARD_SIZE + 40))
    screen.blit(status_surface, status_rect)


def get_cell_from_mouse(pos):
    x, y = pos
    if x < 0 or x >= BOARD_SIZE or y < 0 or y >= BOARD_SIZE:
        return None
    col = x // CELL_SIZE
    row = y // CELL_SIZE
    return row * 3 + col


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Jogo da Velha")
    font = pygame.font.SysFont(None, 28)
    clock = pygame.time.Clock()

    board = [heuristica.EMPTY] * 9
    current = heuristica.PLAYER_X
    game_over = False
    winner = None
    status_text = "Sua vez! Clique em uma célula."

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_over:
                cell = get_cell_from_mouse(event.pos)
                if cell is not None and board[cell] == heuristica.EMPTY and current == heuristica.PLAYER_X:
                    board[cell] = heuristica.PLAYER_X
                    winner = heuristica.winner(board)
                    if winner or heuristica.EMPTY not in board:
                        game_over = True
                    else:
                        current = heuristica.PLAYER_O

            if event.type == pygame.KEYDOWN and game_over:
                if event.key == pygame.K_r:
                    board = [heuristica.EMPTY] * 9
                    current = heuristica.PLAYER_X
                    game_over = False
                    winner = None
                    status_text = "Sua vez! Clique em uma célula."

        if not game_over and current == heuristica.PLAYER_O:
            move = busca.choose_action(board, current)
            if move is not None:
                board[move] = heuristica.PLAYER_O
            winner = heuristica.winner(board)
            if winner or heuristica.EMPTY not in board:
                game_over = True
            else:
                current = heuristica.PLAYER_X

        if game_over:
            if winner == heuristica.PLAYER_X:
                status_text = "Você ganhou! Pressione R para reiniciar."
            elif winner == heuristica.PLAYER_O:
                status_text = "IA ganhou! Pressione R para reiniciar."
            else:
                status_text = "Empate! Pressione R para reiniciar."
        else:
            status_text = "Sua vez! Clique em uma célula." if current == heuristica.PLAYER_X else "IA pensando..."

        draw_board(screen, board, font, status_text)
        pygame.display.flip()
        clock.tick(30)


if __name__ == "__main__":
    main()
