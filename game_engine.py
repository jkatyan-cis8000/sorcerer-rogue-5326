import curses
from typing import List, Tuple
from level_gen import LevelGenerator
from entities import Player, Monster, Chest, Door, Tile
from combat import CombatResolver
from ui import HUD


class GameRenderer:
    """Handles rendering the game grid to terminal using curses."""

    def __init__(self):
        self.stdscr = None

    def setup(self) -> None:
        """Initialize curses for the game."""
        self.stdscr = curses.initscr()
        curses.noecho()
        curses.cbreak()
        self.stdscr.keypad(True)
        curses.curs_set(0)

    def teardown(self) -> None:
        """Restore terminal state."""
        if self.stdscr:
            curses.nocbreak()
            self.stdscr.keypad(False)
            curses.echo()
            curses.endwin()

    def render(self, grid: List[List[str]], player: Player, 
               monsters: List[Monster], chests: List[Chest], door: Door) -> None:
        """Render the complete game state to terminal."""
        if not self.stdscr:
            return

        self.stdscr.clear()
        
        height = len(grid)
        width = len(grid[0]) if height > 0 else 0

        display_grid = [row[:] for row in grid]

        for monster in monsters:
            if monster.is_alive():
                display_grid[monster.y][monster.x] = 'M'

        for chest in chests:
            if not chest.opened:
                display_grid[chest.y][chest.x] = 'C'

        display_grid[door.y][door.x] = 'D'
        display_grid[player.y][player.x] = '@'

        for y in range(min(height, curses.LINES - 4)):
            row_str = ''.join(display_grid[y][:curses.COLS])
            self.stdscr.addstr(y, 0, row_str[:curses.COLS])

        self.stdscr.refresh()


class GameEngine:
    """Main game loop with input handling and state management."""

    def __init__(self):
        self.level_gen = LevelGenerator(80, 80)
        self.grid = []
        self.player = None
        self.monsters = []
        self.chests = []
        self.door = None
        self.combat_resolver = CombatResolver()
        self.renderer = GameRenderer()
        self.hud = HUD()
        self.level = 1
        self.game_over = False
        self.victory = False

    def _spawn_entities(self) -> None:
        """Spawn monsters and chests randomly on floor tiles."""
        self.monsters = []
        self.chests = []

        floor_positions = []
        for y in range(1, self.level_gen.height - 1):
            for x in range(1, self.level_gen.width - 1):
                if self.grid[y][x] == '.' and (x, y) != self.level_gen.start:
                    floor_positions.append((x, y))

        num_monsters = min(10, len(floor_positions) // 10)
        for _ in range(num_monsters):
            if floor_positions:
                idx = __import__('random').randrange(len(floor_positions))
                x, y = floor_positions.pop(idx)
                attack = __import__('random').randint(5, 15)
                self.monsters.append(Monster(x, y, attack))

        num_chests = min(5, len(floor_positions) // 15)
        for _ in range(num_chests):
            if floor_positions:
                idx = __import__('random').randrange(len(floor_positions))
                x, y = floor_positions.pop(idx)
                self.chests.append(Chest(x, y))

    def _load_level(self) -> None:
        """Load a new level."""
        self.grid = self.level_gen.generate()
        self.player = Player(self.level_gen.start[0], self.level_gen.start[1])
        self.door = Door(self.level_gen.door[0], self.level_gen.door[1])
        self._spawn_entities()

    def _handle_input(self) -> bool:
        """Handle player input. Returns False if game should quit."""
        if not self.renderer.stdscr:
            return True

        self.renderer.stdscr.nodelay(True)
        try:
            key = self.renderer.stdscr.getch()
        except:
            return True
        self.renderer.stdscr.nodelay(False)

        if key == -1:
            return True

        if key in (ord('q'), ord('Q')):
            return False

        dx, dy = 0, 0
        if key in (ord('w'), ord('W')):
            dy = -1
        elif key in (ord('s'), ord('S')):
            dy = 1
        elif key in (ord('a'), ord('A')):
            dx = -1
        elif key in (ord('d'), ord('D')):
            dx = 1

        if dx != 0 or dy != 0:
            self._update_state(dx, dy)

        return True

    def _update_state(self, dx: int, dy: int) -> None:
        """Update game state based on player movement."""
        new_x = self.player.x + dx
        new_y = self.player.y + dy

        if not (0 <= new_x < self.level_gen.width and 0 <= new_y < self.level_gen.height):
            return

        tile = self.grid[new_y][new_x]

        if tile == Tile.WALL:
            return

        player_moved = False
        if tile == Tile.FLOOR:
            self.player.x = new_x
            self.player.y = new_y
            player_moved = True

        for monster in self.monsters:
            if monster.is_alive() and monster.x == new_x and monster.y == new_y:
                self.combat_resolver.resolve_combat(self.player, monster)
                if self.player.hp <= 0:
                    self.game_over = True
                return

        for chest in self.chests:
            if not chest.opened and chest.x == new_x and chest.y == new_y:
                healing = chest.use(self.player)
                self.hud.clear_monsters()
                return

        if self.door.x == new_x and self.door.y == new_y:
            self.level += 1
            self._load_level()
            return

        if player_moved:
            self.hud.clear_monsters()

    def _render_ui(self) -> None:
        """Render the HUD."""
        if not self.renderer.stdscr:
            return

        monster_stats = []
        for monster in self.monsters:
            if monster.is_alive():
                stats = self.combat_resolver.get_monster_stats(monster)
                stats['name'] = 'Monster'
                monster_stats.append(stats)

        self.hud.update_player(self.player.hp, 100)
        self.hud.update_monsters(monster_stats)

        hud_str = self.hud.render()
        hud_lines = hud_str.split('\n')
        start_y = self.level_gen.height + 1

        for i, line in enumerate(hud_lines):
            if start_y + i < curses.LINES:
                self.renderer.stdscr.addstr(start_y + i, 0, line[:curses.COLS])

        level_str = f"Level: {self.level}"
        if len(level_str) < curses.COLS:
            self.renderer.stdscr.addstr(0, curses.COLS - len(level_str) - 1, level_str)

        self.renderer.stdscr.refresh()

    def run(self) -> None:
        """Run the main game loop."""
        self._load_level()
        self.renderer.setup()

        try:
            while not self.game_over and not self.victory:
                self.renderer.render(self.grid, self.player, self.monsters, 
                                   self.chests, self.door)
                self._render_ui()

                if not self._handle_input():
                    break

                if self.player.hp <= 0:
                    self.game_over = True

        finally:
            self.renderer.teardown()

        if self.game_over:
            print("Game Over! You died.")
        elif self.victory:
            print("Victory! You reached the door.")


def main():
    """Entry point that ties everything together."""
    engine = GameEngine()
    engine.run()


if __name__ == "__main__":
    main()
