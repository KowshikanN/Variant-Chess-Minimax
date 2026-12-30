# renders game peices and board.
import pygame
from gui.settings import SQUARE_SIZE, DARK_SQUARE, LIGHT_SQUARE, OFFSET_X, OFFSET_Y

# Renders the board
def draw_board(surface, board):
    for x in range(8):
        for y in range(8):

            # Calculates pixel size of each tile
            x_pixels = OFFSET_X + (x * SQUARE_SIZE)
            y_pixels = OFFSET_Y + (y * SQUARE_SIZE)

            # Alternate the tiles
            if (x + y) % 2 == 0:
                pygame.draw.rect(surface, DARK_SQUARE, (x_pixels, y_pixels, SQUARE_SIZE, SQUARE_SIZE))
            else:
                pygame.draw.rect(surface, LIGHT_SQUARE, (x_pixels, y_pixels, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces(surface, board, piece_image):
    return