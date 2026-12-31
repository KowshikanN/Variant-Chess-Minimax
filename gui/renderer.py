# renders game peices and board.
import pygame
from gui.settings import SQUARE_SIZE, DARK_SQUARE, LIGHT_SQUARE, OFFSET_X, OFFSET_Y, BOARD_SIZE
from edges import Board

PIECES = {}

# Renders the board
def draw_board(surface, board):
    for x in range(BOARD_SIZE):
        for y in range(BOARD_SIZE):

            # Calculates pixel size of each tile
            x_pixels = OFFSET_X + (x * SQUARE_SIZE)
            y_pixels = OFFSET_Y + (y * SQUARE_SIZE)

            # Alternate the tiles
            if (x + y) % 2 == 0:
                pygame.draw.rect(surface, DARK_SQUARE, (x_pixels, y_pixels, SQUARE_SIZE, SQUARE_SIZE))
            else:
                pygame.draw.rect(surface, LIGHT_SQUARE, (x_pixels, y_pixels, SQUARE_SIZE, SQUARE_SIZE))

def load_chess_sprites():
    sprites = ['bB', 'bC', 'wB', 'wC', 'bK', 'wK', 'bQ', 'wQ', 'bP', 'wP', 'bF', 'wF', 'bN', 'wN', 'bR', 'wR', 'bZ', 'wZ', 'bF', 'wF']

    for sprite in sprites:
        PIECES[sprite] = pygame.transform.scale(pygame.image.load("./assets/" + sprite + ".png").convert_alpha(), (SQUARE_SIZE, SQUARE_SIZE))

def _piece_symbol(piece) -> str:
    for symbol, cls in Board.pieces.items():
        if isinstance(piece, cls):
            return symbol
    return "?"

def draw_pieces(surface, board, pieces=PIECES):
    for (x, y), piece in board.board.items():
        symbol = _piece_symbol(piece)
        sprite = pieces.get(f"{piece.color}{symbol}")

        if sprite is None:
            continue

        draw_y = 7 - y
        x_pixels = OFFSET_X + (x * SQUARE_SIZE)
        y_pixels = OFFSET_Y + (draw_y * SQUARE_SIZE)
        surface.blit(sprite, (x_pixels, y_pixels))

def board_to_screen_rect(pos: tuple[int, int]) -> pygame.Rect:
    x, y = pos
    screen_x = OFFSET_X + x * SQUARE_SIZE
    screen_y = OFFSET_Y + (7 - y) * SQUARE_SIZE  # matches your boardY = 7 - mouseY mapping
    return pygame.Rect(screen_x, screen_y, SQUARE_SIZE, SQUARE_SIZE)

def draw_highlights(screen: pygame.Surface, state) -> None:
    if state.selected_pos is None:
        return

    move_squares, fire_squares = state.get_highlight_squares()

    # Selected piece border
    pygame.draw.rect(screen, (250, 204, 21), board_to_screen_rect(state.selected_pos), width=3)

    overlay = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)

    # Reachable moves / slings
    for pos in move_squares:
        rect = board_to_screen_rect(pos)
        target = state.board.board.get(pos)
        if target is None:
            overlay.fill((0, 0, 0, 0))
            pygame.draw.circle(
                overlay,
                (74, 222, 128, 150),
                (SQUARE_SIZE // 2, SQUARE_SIZE // 2),
                SQUARE_SIZE // 6,
            )
            screen.blit(overlay, rect.topleft)
        else:
            pygame.draw.rect(screen, (74, 222, 128), rect, width=3)

    # Canon diagonal firing squares
    for pos in fire_squares:
        rect = board_to_screen_rect(pos)
        overlay.fill((248, 113, 113, 85))
        screen.blit(overlay, rect.topleft)
        pygame.draw.rect(screen, (239, 68, 68), rect, width=2)