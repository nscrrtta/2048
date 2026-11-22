from constants import M, N, TILE_SIZE, SLIDE_STEPS, NEW_GAME_BUTTON
from typing import Iterator
from tile import Tile
import pygame
import random


forward = list(range(N))
reverse = forward[::-1]

# Key: arrow key
# Value: (row direction, column direction)
DIRECTIONS = {
    pygame.K_UP:    (-1,  0),
    pygame.K_DOWN:  ( 1,  0),
    pygame.K_LEFT:  ( 0, -1),
    pygame.K_RIGHT: ( 0,  1),
}


class Game:

    def __init__(self):
        self.rows = self.cols = forward
        self.new_game_button = pygame.Rect(NEW_GAME_BUTTON)
        self._new_game()

    def _new_game(self):
        self.game_over = False

        self.grid: list[list[Tile]] = [[None] * N for _ in range(N)]
        for row in range(N):
            for col in range(N):
                self.grid[row][col] = Tile(row, col, self.grid)

        self.score = 0

        for _ in range(min(2, N)):
            self._add_tile(True)

        # For sliding animation
        self.slide_steps = 0

    def handle_event(self, event: pygame.event.Event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == pygame.BUTTON_LEFT:
            if self.new_game_button.collidepoint(event.pos):
                self._new_game()
        elif event.type == pygame.KEYDOWN and not self.game_over:
            if event.key in DIRECTIONS:
                self._move(*DIRECTIONS[event.key])

    def update(self):
        """Advance animations by one frame."""
        for tile in self.yield_tiles():
            tile.animate()

        # If last step in sliding animation
        if self.slide_steps == SLIDE_STEPS:
            self.slide_steps = 0
            self._merge_tiles()
            self._add_tile()
        elif self.slide_steps > 0:
            self.slide_steps += 1

    def yield_tiles(self) -> Iterator[Tile]:
        for row in self.rows:
            for col in self.cols:
                yield self.grid[row][col]

    def _add_tile(self, first_tile=False):
        while True:
            row = random.randint(0, N - 1)
            col = random.randint(0, N - 1)
            tile = self.grid[row][col]
            if tile.value == 0:
                break

        tile.value = tile.slide_value = random.choice([M] * 9 + [2*M])

        if not first_tile:
            self._check_game_over()

        # Animate new tile growing
        tile.tile_size = 0

    def _check_game_over(self):
        self.game_over = True
        for dr, dc in DIRECTIONS.values():
            if self._can_move(dr, dc):
                self.game_over = False
                break

    def _move(self, dr: int, dc: int):
        # Make sure sliding animation from previous move is complete
        if self.slide_steps > 0:
            return

        # Make sure at least one tile can move this direction
        if not self._can_move(dr, dc):
            return

        # Change the order in which tiles are yielded
        self.rows = reverse if dr == 1 else forward
        self.cols = reverse if dc == 1 else forward

        for tile in self.yield_tiles():
            tile.slide_value = tile.value
            tile.tile_size = TILE_SIZE
            tile.move(dr, dc)

        # Start sliding animation
        self.slide_steps = 1

    def _can_move(self, dr: int, dc: int) -> bool:
        for tile in self.yield_tiles():
            if tile.value > 0 and tile.can_move(dr, dc):
                return True
        return False

    def _merge_tiles(self):
        for tile in self.yield_tiles():
            if tile.merged:
                self.score += tile.value
                tile.merged = False

                # Start merging animation
                tile.tile_size = TILE_SIZE + 1
