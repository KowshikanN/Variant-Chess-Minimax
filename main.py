import pygame

from gui.settings import WINDOW_SIZE, BACKGROUND_COLOR
from gui.renderer import draw_board, load_chess_sprites, draw_pieces
from gui.game_state import GameState

# pygame setup
pygame.init()
screen = pygame.display.set_mode(WINDOW_SIZE)
clock = pygame.time.Clock()
running = True

load_chess_sprites()
state = GameState()

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(BACKGROUND_COLOR)

    # RENDER YOUR GAME HERE

    draw_board(screen, state.board)
    draw_pieces(screen, state.board)
            

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()