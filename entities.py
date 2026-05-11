from enum import Enum
import random
from typing import Tuple


class Tile(Enum):
    WALL = "#"
    FLOOR = "."


class Entity:
    def __init__(self, x: int, y: int, hp: int):
        self.x = x
        self.y = y
        self.hp = hp

    def get_position(self) -> Tuple[int, int]:
        return (self.x, self.y)

    def is_alive(self) -> bool:
        return self.hp > 0


class Player(Entity):
    def __init__(self, x: int, y: int):
        super().__init__(x, y, 100)

    def move(self, dx: int, dy: int, level_map: list, width: int, height: int) -> bool:
        new_x = self.x + dx
        new_y = self.y + dy

        if not (0 <= new_x < width and 0 <= new_y < height):
            return False

        tile = level_map[new_y][new_x]
        if tile == Tile.FLOOR:
            self.x = new_x
            self.y = new_y
            return True
        return False


class Monster(Entity):
    def __init__(self, x: int, y: int, attack: int, hp: int = 20):
        super().__init__(x, y, hp)
        self.attack = attack


class Chest:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.opened = False

    def get_position(self) -> Tuple[int, int]:
        return (self.x, self.y)

    def use(self, player: Player) -> int:
        if self.opened:
            return 0
        self.opened = True
        healing = random.randint(20, 30)
        player.hp = min(100, player.hp + healing)
        return healing


class Door:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def get_position(self) -> Tuple[int, int]:
        return (self.x, self.y)
