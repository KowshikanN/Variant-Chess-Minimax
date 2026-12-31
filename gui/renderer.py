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
    sprites = ['bB', 'bC', 'wB', 'wC', 'bK', 'wK', 'bQ', 'wQ', 'bP', 'wP', 'bF', 'wF', 'bN', 'wN', 'bR']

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