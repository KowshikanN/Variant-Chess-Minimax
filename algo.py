import sys
from huristics.king_survival import king_survival
from huristics.zombie_amt import zombie_amt
from huristics.attack_defend import attack_defend

from edges import Board

class MinimaxAI:
    def __init__(self, max_depth=5):
        # Sets the max depth (5 in this case)
        self.max_depth = max_depth

    def minimax(self, board, depth, maximizing_the_player, alpha=-float('inf'), beta=float('inf')):
        
        # Stop when we reach maximum depth or the game is considered over
        if depth == 0 or not any(board.next()):
            # Combines the heuristic's scores to help evaluate the each board state
            combined_score = (
                king_survival(board) +   # Rewards for King survival/capture for win/loss conditions
                zombie_amt(board) +       # Rewards boards with more friendly Zombies
                attack_defend(board)       # Rewards for piece advantage
            )
            return combined_score, None

        # Initializes best_move as None to help track the best move
        best_move = None

        # Checks if the AI is maximizing their score
        if maximizing_the_player:
            max_evaluation_score = -float('inf')  # Max score = negative infinity

            for next_board in board.next():  # Iterate through all the possible moves generated
                # Recursively call minimax to get the minimizing opponent boards
                evaluation_score, _ = self.minimax(next_board, depth - 1, False, alpha, beta)
                if evaluation_score > max_evaluation_score:  # Update the maximum score and best move
                    max_evaluation_score = evaluation_score
                    best_move = next_board
                alpha = max(alpha, evaluation_score)  # Updates maximizing player score
                if beta <= alpha:               # Performs alpha-beta pruning by cuting off unnecessary branches
                    break

            return max_evaluation_score, best_move
        else:
            # Checks if the AI is minimizing their opponent's score
            min_evaluation_score = float('inf')  # Minimum score = positive infinity

            for next_board in board.next():
                # Recursively call minimax to get the maximizing opponent baords
                evaluation_score, _ = self.minimax(next_board, depth - 1, True, alpha, beta)

                if evaluation_score < min_evaluation_score:  # Updates the minimum score and the current best move
                    min_evaluation_score = evaluation_score
                    best_move = next_board
                beta = min(beta, evaluation_score)  # Updates beta with the best score for minimizing the other player
                if beta <= alpha:  # Perform alpha-beta pruning by cuting off unnecessary branches

                    break
            return min_evaluation_score, best_move
