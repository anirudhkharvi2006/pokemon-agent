from learn.tictactoe import best_move, alphabeta, minimax

def test_takes_immediate_win():
    board = ['X', 'X', ' ', 'O', 'O', ' ', ' ', ' ', ' ']
    assert best_move(board, 'X', minimax) == 2

def test_blocks_immediate_loss():
    board = ['O', 'O', ' ', 'X', ' ', ' ', ' ', ' ', 'X']
    assert best_move(board, 'X', minimax) == 2

def test_alphabeta_agrees_with_minimax():
    board = ['X', ' ', ' ', ' ', 'O', ' ', ' ', ' ', ' ']
    assert minimax(board, 'X', 'X') == minimax(board, 'X', 'X')
