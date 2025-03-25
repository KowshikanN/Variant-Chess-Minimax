import sys
from edges import Board
from algo import MinimaxAI

if __name__ == '__main__':
    # Reads the input board and gets the time
    input_board = sys.stdin.read()
    lines = input_board.splitlines()
    
    # Gets the time that is remaining from the input file
    time_left = int(lines[0].split()[2])

    # Sets the depth making it based on the time remaining
    if time_left > 30000:
        depth = 5
    else:
        depth = 3

    # Goes through the board from the input file
    board = Board.from_string(input_board)

    # Initializes the created Minimax AI with the selected depth based on time
    ai = MinimaxAI(max_depth=depth)

    # Gets the best move based on the created minimax algo
    _, best_move = ai.minimax(board, depth=depth, maximizing_the_player=True)

    # Outputs the board of the best move from the algo to board.out
    if best_move:
        print(best_move.to_string())
    else:
        print("No valid moves available.")
