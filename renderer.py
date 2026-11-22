from constants import *
from game import Game
from tile import Tile
import pygame


Colour = tuple[int, int, int]


class GameRenderer:

    def __init__(self, window: pygame.Surface, game: Game):
        self.window = window
        self.game = game

        new_game_center = game.new_game_button.center

        # Static
        self.game_over_text = Text('Game Over!', TEXT_FONT_SIZE, TEXT_COLOUR, center=GAME_OVER_CENTER)
        self.new_game_text  = Text('New Game',   TEXT_FONT_SIZE, TEXT_COLOUR, center=new_game_center)

        # Dynamic
        self.score_text = Text('', TEXT_FONT_SIZE, TEXT_COLOUR, center=SCORE_CENTER)

        # Draw the first frame, and one frame after each animation ends
        self.needs_redraw = True

    def draw(self):
        animating = self._animation_in_progress()
        if not animating and not self.needs_redraw:
            return
        self.needs_redraw = animating

        self.window.fill(BG_COLOUR)
        self._draw_board()
        for tile in self.game.yield_tiles():
            self._draw_tile(tile)
        self._draw_text()

    def _animation_in_progress(self) -> bool:
        if self.game.slide_steps > 0:
            return True
        for tile in self.game.yield_tiles():
            if tile.tile_size != TILE_SIZE:
                return True
        return False

    def _draw_board(self):
        rect = pygame.Rect(LEFT_EDGE, TOP_EDGE, BOARD_SIZE, BOARD_SIZE)
        pygame.draw.rect(self.window, BOARD_COLOUR, rect, border_radius=4)

        for tile in self.game.yield_tiles():
            x, y = self._tile_center(tile)
            self._draw_square(x, y, TILE_SIZE, EMPTY_TILE_COLOUR)

    def _draw_tile(self, tile: Tile):
        slide_steps = self.game.slide_steps

        # Center x, y coordinates
        x, y = self._tile_center(tile)
        x += tile.dx * slide_steps * SLIDE_SPEED
        y += tile.dy * slide_steps * SLIDE_SPEED

        # If tile is sliding, use tile.slide_value
        value = tile.slide_value if slide_steps > 0 else tile.value
        if value == 0:
            return

        tile_colour, font_colour = TILE_APPEARANCE.get(value // M, DEFAULT_TILE_APPEARANCE)
        self._draw_square(x, y, tile.tile_size, tile_colour)

        font_size = int(self._get_font_size(value) * tile.tile_size / TILE_SIZE)
        if font_size <= 0:
            return

        # Size and position change while animating, so create a new Text each frame
        Text(str(value), font_size, font_colour, center=(x, y)).draw(self.window)

    def _draw_square(self, x: float, y: float, size: int, colour: Colour):
        """Draw a rounded square of the given size, centered at (x, y)."""
        rect = pygame.Rect(x - size // 2, y - size // 2, size, size)
        pygame.draw.rect(self.window, colour, rect, border_radius=4)

    def _draw_text(self):
        self.score_text.set(f'Score: {self.game.score}')
        self.score_text.draw(self.window)
        self.new_game_text.draw(self.window)
        if self.game.game_over:
            self.game_over_text.draw(self.window)

    def _tile_center(self, tile: Tile) -> tuple[float, float]:
        x = TILE_SIZE * (tile.col + 0.5) + TILE_SPACING * (tile.col + 1) + LEFT_EDGE
        y = TILE_SIZE * (tile.row + 0.5) + TILE_SPACING * (tile.row + 1) + TOP_EDGE
        return x, y

    def _get_font_size(self, value: int) -> int:
        # Text width is ~0.4 * font size per digit, so scaling the size by
        # 1 / digits keeps the number at ~89% of the tile's width.
        # Short numbers are capped at 300 // N so they don't get too big.
        digits = len(str(value))
        return min(300 // N, 800 // (N * digits))


class Text:

    # Fonts cached by size. Created on first use,
    # since pygame must be initialized before a font can be loaded.
    _fonts: dict[int, pygame.font.Font] = {}

    def __init__(self, text: str, size: int, colour: Colour, **rect_kwargs):
        self.font = Text._get_font(size)
        self.rect_kwargs = rect_kwargs
        self.colour = colour
        self.text = None
        self.set(text)

    @classmethod
    def _get_font(cls, size: int) -> pygame.font.Font:
        if size not in cls._fonts:
            cls._fonts[size] = pygame.font.Font(None, size)
        return cls._fonts[size]

    def set(self, text: str):
        if text == self.text:
            return
        self.text = text
        self.surface = self.font.render(text, True, self.colour)
        self.rect = self.surface.get_rect(**self.rect_kwargs)

    def draw(self, window: pygame.Surface):
        window.blit(self.surface, self.rect)
