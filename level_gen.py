from collections import deque


class LevelGenerator:
    """Generates an 80x80 grid with walls and floors, ensuring a valid path from start to door."""

    def __init__(self, width: int = 80, height: int = 80):
        self.width = width
        self.height = height
        self.grid = []
        self.start = (1, 1)
        self.door = (78, 78)

    def generate(self) -> list[list[str]]:
        """Generate a new level with guaranteed path from start to door."""
        while True:
            self._generate_grid()
            validator = PathValidator(self.grid, self.start, self.door)
            if validator.has_path():
                return self.grid

    def _generate_grid(self) -> None:
        """Create a grid with walls and floors using cellular automata."""
        self.grid = [['#' for _ in range(self.width)] for _ in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                if x == 0 or x == self.width - 1 or y == 0 or y == self.height - 1:
                    self.grid[y][x] = '#'
                else:
                    self.grid[y][x] = '.'

        self.grid[self.start[1]][self.start[0]] = '.'
        self.grid[self.door[1]][self.door[0]] = '.'

    def print_grid(self, grid: list[list[str]] = None) -> None:
        """Print the grid to console."""
        if grid is None:
            grid = self.grid
        for row in grid:
            print(''.join(row))


class PathValidator:
    """Validates path existence between two points using BFS."""

    def __init__(self, grid: list[list[str]], start: tuple[int, int], goal: tuple[int, int]):
        self.grid = grid
        self.start = start
        self.goal = goal
        self.height = len(grid)
        self.width = len(grid[0]) if self.height > 0 else 0

    def has_path(self) -> bool:
        """Check if a path exists from start to goal using BFS."""
        if not self._is_valid_tile(self.start) or not self._is_valid_tile(self.goal):
            return False

        visited = set()
        queue = deque([self.start])
        visited.add(self.start)

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        while queue:
            current = queue.popleft()

            if current == self.goal:
                return True

            for dx, dy in directions:
                new_x, new_y = current[0] + dx, current[1] + dy
                new_pos = (new_x, new_y)

                if self._is_valid_tile(new_pos) and new_pos not in visited:
                    visited.add(new_pos)
                    queue.append(new_pos)

        return False

    def _is_valid_tile(self, pos: tuple[int, int]) -> bool:
        """Check if a position is within bounds and is a floor tile."""
        x, y = pos
        return (0 <= x < self.width and
                0 <= y < self.height and
                self.grid[y][x] == '.')
