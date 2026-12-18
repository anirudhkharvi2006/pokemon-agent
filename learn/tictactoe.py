win_lines = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner(board):
    for a, b, c in win_lines:
        if board[a] != ' ' and board[a] == board[b] == board[c]:
            return board[a]
    return None

def moves(board):
    return [i for i, cell in enumerate(board) if cell == ' ']

def play(board, move, player):
    new = list(board)
    new[move] = player
    return new

def other(player):
    return 'O' if player == 'X' else 'X'

nodes = 0

def minimax(board, player, me):
    global nodes
    nodes += 1
    w = winner(board)
    if w == me:
        return 1
    if w is not None:
        return -1
    if not moves(board):
        return 0
    values = [minimax(play(board, m, player), other(player), me) for m in moves(board)]
    return max(values) if player == me else min(values)

def alphabeta(board, player, me, alpha = -2, beta = 2):
    global nodes
    nodes += 1
    w = winner(board)
    if w == me:
        return 1
    if w is not None:
        return -1
    if not moves(board):
        return 0
    if player == me:
        best = -2
        for m in moves(board):
            best = max(best, alphabeta(play(board, m, player), other(player), me, alpha, beta))
            alpha = max(alpha, best)
            if alpha >= beta:
                break
        return best
    best = 2
    for m in moves(board):
        best = min(best, alphabeta(play(board, m, player), other(player), me, alpha, beta))
        beta = min(beta, best)
        if alpha >= beta:
            break
    return best

def best_move(board, player, search):
    best, best_val = None, -3
    for m in moves(board):
        val = search(play(board, m, player), other(player), player)
        if val > best_val:
            best, best_val = m, val
    return best

if __name__ == '__main__':
    empty = [' ']*9
    nodes = 0
    minimax(empty, 'X', 'X')
    print('minimax nodes:', nodes)
    nodes = 0
    alphabeta(empty, 'X', 'X')
    print('alphabeta nodes:', nodes)
