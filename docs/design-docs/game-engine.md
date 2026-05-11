# Game Engine Design Document

## Overview
The game engine (`game_engine.py`) is the core of the roguelike game, coordinating the game loop, input handling, rendering, and state management.

## Architecture

### Components

#### GameRenderer
- Handles terminal rendering using curses
- `setup()`: Initialize curses (no echo, no delay, keypad mode, hide cursor)
- `teardown()`: Restore terminal state (echo, delay, keypad off, show cursor)
- `render()`: Draw the grid, entities (player @, monsters M, chests C, door D)

#### GameEngine
- Main game loop controller
- `__init__()`: Initialize level generator, player, monsters, chests, door, combat resolver, renderer, HUD
- `run()`: Main loop (while not game_over/victory: render → handle_input → update_state)
- `_load_level()`: Generate new grid, spawn player, door, monsters, chests
- `_spawn_entities()`: Randomly place monsters and chests on floor tiles
- `_handle_input()`: Process W/A/S/D keys for movement, Q to quit
- `_update_state()`: Handle movement, collision detection (walls, monsters, chests, door)
- `_render_ui()`: Update and display HUD with player HP and monster stats

## Game State

### Player
- Position (x, y)
- HP (health points)
- Starting position from level generator

### Entities
- **Monsters**: Spawned randomly, attack on collision, HP tracking
- **Chests**: Spawned randomly, heal player on interaction, track opened state
- **Door**: Single per level, next level on interaction

### Level System
- Infinite levels (level counter increments)
- 80x80 grid per level
- New entities spawned each level

## Input Handling

### Movement Keys
- `W` / `w`: Move up (dy = -1)
- `S` / `s`: Move down (dy = 1)
- `A` / `a`: Move left (dx = -1)
- `D` / `d`: Move right (dx = 1)

### Other Keys
- `Q` / `q`: Quit game

### Input Flow
1. Non-blocking getch() for input
2. Key mapping to direction
3. Collision checks before movement
4. Combat resolution for monster collisions

## Collision Detection

### Priority Order
1. **Walls**: Block movement (grid[y][x] == '#')
2. **Monsters**: Combat on collision (`CombatResolver.resolve_combat()`)
3. **Chests**: Heal player, mark opened
4. **Door**: Advance to next level
5. **Floor**: Allow movement

## Rendering

### Grid Display
- 80x80 tile grid rendered to terminal
- Wall: `#`
- Floor: `.`
- Player: `@`
- Monster: `M`
- Chest: `C`
- Door: `D`

### HUD Display
- Player HP bar: `[#####-----]` format
- Monster stats: Name, HP, attack
- Level counter in top-right corner

## Game Loop

```
1. Load level (grid, entities)
2. Render grid + HUD
3. Handle input (movement or quit)
4. Update state (collision checks)
5. Repeat until game_over or victory
```

## Error Handling
- curses exceptions handled gracefully (nodelay mode, input errors)
- Index bounds checking for grid access
- Combat results checked for player death

## Dependencies
- `level_gen.py`: `LevelGenerator` for map generation
- `entities.py`: `Player`, `Monster`, `Chest`, `Door`, `Tile` classes
- `combat.py`: `CombatResolver` for combat logic
- `ui.py`: `HUD` for display
- `curses`: Terminal rendering (Python stdlib)

## Future Enhancements
- Health potion drops from monsters
- Weapon/armor upgrades
- Enemy AI pathfinding
- Sound effects
- Save/load game state
