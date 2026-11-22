# Tile values are multiples of M. Must be greater than 0
M = 2

# Play on N x N grid
N = 4
assert N > 0, 'N must be greater than 0'

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

TILE_SIZE = 360 // N
TILE_SPACING = 40 // N

BOARD_SIZE = TILE_SIZE * N + TILE_SPACING * (N + 1)

# Distance from left edge of window to board
LEFT_EDGE = (WINDOW_WIDTH - BOARD_SIZE) // 2

# Distance from top edge of window to board
TOP_EDGE = (WINDOW_HEIGHT - BOARD_SIZE) // 2 + 10

SLIDE_SPEED = 40 // N
SLIDE_STEPS = (TILE_SIZE + TILE_SPACING) // SLIDE_SPEED

# Increase size by this amount each frame for merge animation
MERGE_STEP = 16 // N
# Increase size by this amount each frame when a tile first spawns
GROW_STEP = 32 // N
# Tiles grow to this size when they merge
MERGE_SIZE = 80 // N + TILE_SIZE

# Where text is rendered
GAME_OVER_CENTER = WINDOW_WIDTH // 2, 30
SCORE_CENTER     = WINDOW_WIDTH // 2, 75

# Clickable "New Game" button: (left, top, width, height)
NEW_GAME_BUTTON = (WINDOW_WIDTH // 2 - 90, 540, 180, 40)

TEXT_FONT_SIZE = 50

FPS = 60

BG_COLOUR         = (241, 243, 226)
BOARD_COLOUR      = (180, 170, 150)
EMPTY_TILE_COLOUR = (198, 190, 169)
TEXT_COLOUR       = (20, 20, 20)

# Key: tile value / M
# Value: tile colour, font colour
TILE_APPEARANCE = {
    1:     [(238, 228, 218), (119, 110, 101)],
    2:     [(237, 224, 200), (119, 110, 101)],
    4:     [(242, 177, 121), (249, 246, 242)],
    8:     [(245, 149,  99), (249, 246, 242)],
    16:    [(246, 124,  95), (249, 246, 242)],
    32:    [(246,  94,  59), (249, 246, 242)],
    64:    [(237, 207, 114), (249, 246, 242)],
    128:   [(237, 204,  97), (249, 246, 242)],
    256:   [(237, 200,  80), (249, 246, 242)],
    512:   [(237, 197,  63), (249, 246, 242)],
    1024:  [(237, 194,  46), (249, 246, 242)],
    2048:  [(243, 119, 137), (249, 246, 242)],
    4096:  [(236,  89, 107), (249, 246, 242)],
    8192:  [(243,  84,  81), (249, 246, 242)],
    16384: [(124, 191, 225), (249, 246, 242)],
    32768: [(109, 174, 234), (249, 246, 242)],
    65536: [(49,  142, 201), (249, 246, 242)]
}

# Appearance for tiles not in TILE_APPEARANCE
DEFAULT_TILE_APPEARANCE = [(50, 50, 50), (250, 250, 250)]
