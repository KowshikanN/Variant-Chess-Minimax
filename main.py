import pygame

from gui.settings import WINDOW_SIZE, BACKGROUND_COLOR, SQUARE_SIZE, OFFSET_X, OFFSET_Y
from gui.renderer import draw_board, load_chess_sprites, draw_pieces, draw_highlights, draw_game_over
from gui.game_state import GameState

# pygame setup
pygame.init()
screen = pygame.display.set_mode(WINDOW_SIZE)
clock = pygame.time.Clock()
running = True

load_chess_sprites()
state = GameState()
restart_rect: pygame.Rect | None = None

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Keyboard shortcut to reset the board and clear winner state at any time.
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            state.reset()
        # Gets the mouse location when pressed down and converts it to board position
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_coordinate = pygame.mouse.get_pos()
            # Once a winner is decided, route clicks only to the Restart button
            if state.winner is not None:
                if restart_rect and restart_rect.collidepoint((mouse_coordinate[0], mouse_coordinate[1])):
                    state.reset()
                continue

            # Converts screen pixels into board grid coordinates
            boardX = (mouse_coordinate[0]- OFFSET_X) // SQUARE_SIZE
            mouseY = (mouse_coordinate[1] - OFFSET_Y) // SQUARE_SIZE
            boardY = 7 - mouseY

            # Ignores outside the viewable board
            if 0 <= boardX < 8 and 0 <= boardY < 8:
                state.handle_click((boardX, boardY))


    # fill the screen with a color to wipe away anything from last frame
    screen.fill(BACKGROUND_COLOR)

    # RENDER YOUR GAME HERE
    draw_board(screen, state.board)
    draw_highlights(screen, state)
    draw_pieces(screen, state.board)
    restart_rect = draw_game_over(screen, state)

    # flip() the display to put your work on screen
    pygame.display.flip()

    if running and state.winner is None and state.is_ai_turn():
        state.make_ai_move()

    clock.tick(60)  # limits FPS to 60

pygame.quit()