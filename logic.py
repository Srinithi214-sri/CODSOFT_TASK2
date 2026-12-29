
import math

HUMAN = "X"
AI = "O"
EMPTY = " "

def create_board():
    return [EMPTY] * 9


def check_winner(board):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] and board[a] != EMPTY:
            return board[a]

    return None


def is_draw(board):
    return EMPTY not in board and check_winner(board) is None


def minimax(board, is_maximizing, alpha, beta):
    winner = check_winner(board)

    if winner == AI:
        return 1

    if winner == HUMAN:
        return -1

    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                score = minimax(board, False, alpha, beta)
                board[i] = EMPTY

                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                score = minimax(board, True, alpha, beta)
                board[i] = EMPTY

                best_score = min(best_score, score)
                beta = min(beta, best_score)

                if beta <= alpha:
                    break

        return best_score


def get_best_move(board):
    best_score = -math.inf
    best_move = None

    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False, -math.inf, math.inf)
            board[i] = EMPTY

            if score > best_score:
                best_score = score
                best_move = i

    return best_move


def make_move(board, position, player):
    if position < 0 or position >= 9:
        return False

    if board[position] != EMPTY:
        return False

    if check_winner(board) is not None or is_draw(board):
        return False

    board[position] = player
    return True
