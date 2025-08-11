import pygame, random, sys

# --- Config ---
COLS, ROWS = 10, 20
SIZE = 30
W, H = COLS * SIZE, ROWS * SIZE
FPS = 60

# Colors
BLACK = (0, 0, 0)
GRAY = (40, 40, 40)
WHITE = (220, 220, 220)

COLORS = [
    (0, 240, 240),   # I
    (0, 0, 240),     # J
    (240, 160, 0),   # L
    (240, 240, 0),   # O
    (0, 240, 0),     # S
    (160, 0, 240),   # T
    (240, 0, 0),     # Z
]

# Tetromino shapes as 4x4 matrices
SHAPES = [
    [["....",
      "0000",
      "....",
      "...."],
     ["..0.",
      "..0.",
      "..0.",
      "..0."]],
    [["0...",
      "000.",
      "....",
      "...."],
     [".00.",
      ".0..",
      ".0..",
      "...."],
     ["....",
      "000.",
      "..0.",
      "...."],
     ["..0.",
      "..0.",
      ".00.",
      "...."]],
    [["..0.",
      "000.",
      "....",
      "...."],
     ["..0.",
      "..0.",
      "..00",
      "...."],
     ["....",
      "000.",
      "0...",
      "...."],
     ["00..",
      ".0..",
      ".0..",
      "...."]],
    [[".00.",
      ".00.",
      "....",
      "...."]],  # O
    [[".00.",
      "00..",
      "....",
      "...."],
     [".0..",
      ".00.",
      "..0.",
      "...."]],
    [[".0..",
      "000.",
      "....",
      "...."],
     [".0..",
      ".00.",
      ".0..",
      "...."],
     ["....",
      "000.",
      ".0..",
      "...."],
     [".0..",
      "00..",
      ".0..",
      "...."]],
    [["00..",
      ".00.",
      "....",
      "...."],
     ["..0.",
      ".00.",
      ".0..",
      "...."]],
]

def shape_cells(shape, rot, ox, oy):
    grid = SHAPES[shape][rot % len(SHAPES[shape])]
    cells = []
    for y in range(4):
        for x in range(4):
            if grid[y][x] == '0':
                cells.append((ox + x, oy + y))
    return cells

def in_bounds(x, y):
    return 0 <= x < COLS and 0 <= y < ROWS

def collides(board, cells):
    for x, y in cells:
        if not in_bounds(x, y) or board[y][x] != -1:
            return True
    return False

def new_piece():
    s = random.randrange(len(SHAPES))
    color = COLORS[s]
    # spawn roughly top-center
    return {"shape": s, "rot": 0, "x": COLS // 2 - 2, "y": 0, "color": color}

def lock_piece(board, piece):
    for x, y in shape_cells(piece["shape"], piece["rot"], piece["x"], piece["y"]):
        if in_bounds(x, y):
            board[y][x] = piece["shape"]

def clear_lines(board):
    new_rows = [row for row in board if -1 in row]
    cleared = ROWS - len(new_rows)
    while len(new_rows) < ROWS:
        new_rows.insert(0, [-1] * COLS)
    return new_rows, cleared

def hard_drop(board, piece):
    while True:
        test = piece.copy()
        test["y"] += 1
        if collides(board, shape_cells(test["shape"], test["rot"], test["x"], test["y"])):
            return piece
        piece = test

def draw_board(surf, board):
    surf.fill(BLACK)
    # cells
    for y in range(ROWS):
        for x in range(COLS):
            v = board[y][x]
            if v != -1:
                pygame.draw.rect(surf, COLORS[v],
                                 (x * SIZE, y * SIZE, SIZE - 1, SIZE - 1))
    # grid lines
    for x in range(COLS + 1):
        pygame.draw.line(surf, GRAY, (x * SIZE, 0), (x * SIZE, H))
    for y in range(ROWS + 1):
        pygame.draw.line(surf, GRAY, (0, y * SIZE), (W, y * SIZE))

def draw_pi_
