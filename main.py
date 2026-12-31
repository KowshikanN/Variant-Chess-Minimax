import pygame

from gui.settings import WINDOW_SIZE, BACKGROUND_COLOR, SQUARE_SIZE, OFFSET_X, OFFSET_Y
from gui.renderer import draw_board, load_chess_sprites, draw_pieces, draw_highlights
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
        # Gets the mouse location when pressed down and converts it to board position
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_coordinate = pygame.mouse.get_pos()
            boardX = (mouse_coordinate[0]- OFFSET_X) // SQUARE_SIZE
            mouseY = (mouse_coordinate[1] - OFFSET_Y) // SQUARE_SIZE
            boardY = 7 - mouseY

            if 0 <= boardX < 8 and 0 <= boardY < 8:
                state.handle_click((boardX, boardY))


    # fill the screen with a color to wipe away anything from last frame
    screen.fill(BACKGROUND_COLOR)

    # RENDER YOUR GAME HERE

    draw_board(screen, state.board)
    draw_highlights(screen, state)
    draw_pieces(screen, state.board)

    # flip() the display to put your work on screen
    pygame.display.flip()

    if running and state.is_ai_turn():
        state.make_ai_move()

    clock.tick(60)  # limits FPS to 60

pygame.quit()