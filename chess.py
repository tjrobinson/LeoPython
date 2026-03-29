colours = ["W", "B"]

class square:
    def __init__(self, col, row, piece, colour):
        self.col = col
        self.row = row
        self.piece = piece

board = [[square(x, y, None, colours[(x * y) % 2]) for x in range(1, 8)] for y in range(1, 8)]

class piece:
    def __init__(self, col, row, colour, Piece):
        self.colour = colour
        self.col = col
        self.row = row
        board[row, col].piece = Piece
    def move_to(col, row):
        board[self.row, self.col].piece = None
        board[row, col].piece = self.Piece
        self.col = col
        self.row = row
    def taken(self):
        board[self.row, self.col].piece = None
        self.col = 0
        self.row = 0

class pawn(piece):
    pass
class rook(piece):
    pass
class bishop(piece):
    pass
class knight(piece):
    pass
class queen(piece):
    pass
class king(piece):
    pass
