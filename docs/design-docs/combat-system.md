# Combat System Design

## Overview

The `combat.py` module implements the combat system for the roguelike game. It handles damage calculation when the player touches monsters and provides helper functions for UI display of monster stats.

## Components

### CombatResolver

The main class that handles combat interactions.

#### `resolve_combat(player, monster) -> dict`

Called when player's position matches a monster's position. Reduces player HP by the monster's attack value.

**Parameters:**
- `player`: Player object with `hp` attribute
- `monster`: Monster object with `attack` attribute

**Returns:**
```python
{
    'damaged': True,
    'damage_dealt': int,
    'player_hp_after': int,
    'monster_position': (x, y),
    'monster_attack': int
}
```

**Behavior:**
1. Takes monster's attack value
2. Subtracts it from player's current HP
3. Ensures HP doesn't go below 0
4. Stores result in `last_combat_result`
5. Returns detailed combat result

#### `get_monster_stats(monster) -> dict`

Returns monster statistics for UI display.

**Parameters:**
- `monster`: Monster object

**Returns:**
```python
{
    'hp': int,
    'attack': int
}
```

#### `get_combat_result() -> dict`

Returns the result of the last combat resolution.

## Combat Resolution Flow

1. Game engine checks if player position matches any monster position
2. If match found, call `combat_resolver.resolve_combat(player, monster)`
3. CombatResolver calculates: `damage = monster.attack`
4. Player HP is reduced: `player.hp = max(0, player.hp - damage)`
5. Result is stored and returned to game engine
6. Game engine updates game state and rendering

## Edge Cases Handled

- **HP floor**: Player HP is clamped to minimum 0 (player doesn't go into negative HP)
- **No combat result**: `get_combat_result()` returns `None` if no combat has occurred yet
- **Multiple monsters**: Game engine can call `resolve_combat()` for each monster at player position

## Usage Example

```python
from combat import CombatResolver
from entities import Player, Monster

resolver = CombatResolver()
player = Player(5, 5)
monster = Monster(5, 5, attack=15, hp=20)

result = resolver.resolve_combat(player, monster)
# result = {
#     'damaged': True,
#     'damage_dealt': 15,
#     'player_hp_after': 85,
#     'monster_position': (5, 5),
#     'monster_attack': 15
# }

stats = resolver.get_monster_stats(monster)
# stats = {'hp': 20, 'attack': 15}
```
