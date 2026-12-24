import chess

fen = str(input())

board = chess.Board(fen)

checkmate = 100000

maximum = 1000000

pawn_val = 100

knight_val = 320

bishop_val = 330

rook_val = 500

queen_val = 900

king_val = 20000

pawn_squares = [
     0,   0,   0,   0,   0,   0,   0,   0,
    50,  50,  50,  50,  50,  50,  50,  50,
    10,  10,  20,  30,  30,  20,  10,  10,
     5,   5,  10,  25,  25,  10,   5,   5,
     0,   0,   0,  20,  20,   0,   0,   0,
     5,  -5, -10,   0,   0, -10,  -5,   5,
     5,  10,  10, -20, -20,  10,  10,   5,
     0,   0,   0,   0,   0,   0,   0,   0,
]

knight_squares = [
    -50, -40, -30, -30, -30, -30, -40, -50,
    -40, -20,   0,   0,   0,   0, -20, -40,
    -30,   0,  10,  15,  15,  10,   0, -30,
    -30,   5,  15,  20,  20,  15,   5, -30,
    -30,   0,  15,  20,  20,  15,   0, -30,
    -30,   5,  10,  15,  15,  10,   5, -30,
    -40, -20,   0,   5,   5,   0, -20, -40,
    -50, -40, -30, -30, -30, -30, -40, -50,
]

bishop_squares = [
    -20, -10, -10, -10, -10, -10, -10, -20,
    -10,   0,   0,   0,   0,   0,   0, -10,
    -10,   0,   5,  10,  10,   5,   0, -10,
    -10,   5,   5,  10,  10,   5,   5, -10,
    -10,   0,  10,  10,  10,  10,   0, -10,
    -10,  10,  10,  10,  10,  10,  10, -10,
    -10,   5,   0,   0,   0,   0,   5, -10,
    -20, -10, -10, -10, -10, -10, -10, -20,
]

rook_squares = [
     0,   0,   0,   0,   0,   0,   0,   0,
     5,  10,  10,  10,  10,  10,  10,   5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
     0,   0,   0,   5,   5,   0,   0,   0,
]

queen_squares = [
    -20, -10, -10,  -5,  -5, -10, -10, -20,
    -10,   0,   0,   0,   0,   0,   0, -10,
    -10,   0,   5,   5,   5,   5,   0, -10,
     -5,   0,   5,   5,   5,   5,   0,  -5,
      0,   0,   5,   5,   5,   5,   0,  -5,
    -10,   5,   5,   5,   5,   5,   0, -10,
    -10,   0,   5,   0,   0,   0,   0, -10,
    -20, -10, -10,  -5,  -5, -10, -10, -20,
]

king_squares = [
    -30, -40, -40, -50, -50, -40, -40, -30,
    -30, -40, -40, -50, -50, -40, -40, -30,
    -30, -40, -40, -50, -50, -40, -40, -30,
    -30, -40, -40, -50, -50, -40, -40, -30,
    -20, -30, -30, -40, -40, -30, -30, -20,
    -10, -20, -20, -20, -20, -20, -20, -10,
     20,  20,   0,   0,   0,   0,  20,  20,
     20,  30,  10,   0,   0,  10,  30,  20,
]

piece_values = {
    chess.PAWN: pawn_val,
    chess.KNIGHT: knight_val,
    chess.BISHOP: bishop_val,
    chess.ROOK: rook_val,
    chess.QUEEN: queen_val,
    chess.KING: king_val,
}

piece_squares = {
    chess.PAWN: pawn_squares,
    chess.KNIGHT: knight_squares,
    chess.BISHOP: bishop_squares,
    chess.ROOK: rook_squares,
    chess.QUEEN: queen_squares,
    chess.KING: king_squares,
}

def static_eval(board):
    white_score = 0
    black_score = 0
    for square, piece in board.piece_map().items():
        if piece.color == chess.WHITE:
            white_score += piece_values[piece.piece_type] + piece_squares[piece.piece_type][square ^ 56]
        elif piece.color == chess.BLACK:
            black_score += piece_values[piece.piece_type] + piece_squares[piece.piece_type][square]
    #print(f"white = {white_score} \n black = {black_score} \n overall = {white_score - black_score}")
    return white_score - black_score

def move_eval(board, move, depth):
    board.push(move)
    if board.is_checkmate():
        if board.turn == chess.WHITE:
            score = -checkmate - depth
        else:
            score = checkmate + depth
    elif board.is_stalemate() or board.is_insufficient_material() or board.is_repetition(2) or board.can_claim_fifty_moves():
        score = 0
    else:
        if board.turn == chess.WHITE:
            score = -1000000
            if depth > 0:
                for m in list(board.legal_moves):
                    score = max(move_eval(board, m, depth - 1), score) 
            else:
                score = static_eval(board)
        else:
            score = 1000000
            if depth > 0:
                for m in list(board.legal_moves):
                    score = min(move_eval(board, m, depth - 1), score) 
            else:
                score = static_eval(board)
    board.pop()
    return score

def pick_move(board, depth):
    alpha = -maximum
    beta = maximum
    moves = list(board.legal_moves)
    best_move = None
    if board.turn == chess.WHITE:
        best_score = -1000000
        for m in moves:
            score = move_eval(board, m, depth)
            if score > best_score:
                best_score = score
                best_move = m
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
    else:
        best_score = 1000000
        for m in moves:
            score = move_eval(board, m, depth)
            if score < best_score:
                best_score = score
                best_move = m
                beta = min(beta, score)
                if beta <= alpha:
                    break
    return best_move

print(board)
move = pick_move(board, 3)
board.push(move)
print(move)
print(board)