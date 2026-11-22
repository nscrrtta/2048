from constants import N, TILE_SIZE, MERGE_STEP, GROW_STEP, MERGE_SIZE


class Tile:

    def __init__(self, row: int, col: int, grid: list):
        self.row, self.col = row, col
        self.grid: list[list[Tile]] = grid

        self.value = 0
        self.merged = False

        # For growing/merging animations
        self.tile_size = TILE_SIZE

        # For sliding animation (in grid units)
        self.dx = self.dy = self.slide_value = 0

    def move(self, dr: int, dc: int):
        val = self.value
        curr_tile = self

        while val > 0 and curr_tile.can_move(dr, dc):
            prev_tile = curr_tile
            curr_tile = curr_tile._get_next(dr, dc)

            if curr_tile.value == prev_tile.value and not curr_tile.merged:
                curr_tile.merged = True

            if curr_tile.value == 0 or curr_tile.merged:
                curr_tile.value += prev_tile.value
                prev_tile.value = 0

            if curr_tile.merged:
                break

        self.dx = curr_tile.col - self.col
        self.dy = curr_tile.row - self.row

    def can_move(self, dr: int, dc: int) -> bool:
        row, col = self.row + dr, self.col + dc

        if row < 0 or row >= N or col < 0 or col >= N:
            return False

        next_tile = self._get_next(dr, dc)
        if next_tile.merged:
            return False

        return next_tile.value == self.value \
            or next_tile.value == 0

    def _get_next(self, dr: int, dc: int) -> 'Tile':
        return self.grid[self.row + dr][self.col + dc]

    def animate(self):
        # Animate new tile growing
        if self.tile_size < TILE_SIZE:
            self.tile_size = min(TILE_SIZE, self.tile_size + GROW_STEP)
        # Animate tile merging
        elif TILE_SIZE < self.tile_size < MERGE_SIZE:
            self.tile_size += MERGE_STEP
        # Standard tile size
        else:
            self.tile_size = TILE_SIZE
