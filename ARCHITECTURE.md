# Architecture - Sorcerer Rogue Roguelike

## Overview
A Tower of the Sorcerer-inspired roguelike game with an 80x80 grid map, keyboard controls, procedural level generation with guaranteed paths, combat, and HP-restoring chests.

## Module Structure

### 1. `game_engine.py` (Game Loop & Rendering)
**Responsibility:** Main game loop, rendering the grid, handling input, and orchestrating game state.

**Key Components:**
- `GameEngine`: Main class managing game state
- `Renderer`: Handles curses-based terminal rendering
- `InputHandler`: Processes W/A/S/D key presses

**Interfaces:**
- Exposes: `run_game()`, `get_player()`, `get_level()`, `render()`
- Requires: Input handling, display update mechanism

---

### 2. `level_gen.py` (Level Generation)
**Responsibility:** Procedural generation of 80x80 grids with guaranteed paths from start to door.

**Key Components:**
- `LevelGenerator`: Generates floor/wall layout
- `PathValidator`: Uses BFS to ensure connectivity
- `DoorPlacer`: Places door at valid end position

**Interfaces:**
- Exposes: `generate_level()`, `validate_path(start, door)`
- Requires: Grid dimensions (80x80)

---

### 3. `entities.py` (Game Entities)
**Responsibility:** Player, Monsters, Chests, Door, and Tile definitions.

**Key Components:**
- `Player`: Has HP, position, movement logic
- `Monster`: Has HP, position, attacks player on contact
- `Chest`: Restores 20-30 HP on player contact
- `Door`: Level exit point
- `Tile`: Enum for wall/floor types

**Interfaces:**
- Exposes: `Player.move(x, y)`, `Monster.attack(player)`, `Chest.restore_hp(player)`
- Requires: Grid coordinate system

---

### 4. `combat.py` (Combat System)
**Responsibility:** Handles combat mechanics when player touches monsters.

**Key Components:**
- `CombatResolver`: Calculates damage, HP reduction

**Interfaces:**
- Exposes: `resolve_combat(player, monster)`, `get_monster_stats()`
- Requires: Player and Monster objects with HP stats

---

### 5. `ui.py` (User Interface)
**Responsibility:** Minimal HUD displaying player HP and monster stats.

**Key Components:**
- `HUD`: Heads-up display renderer
- `MonsterStats`: Shows current encounter stats

**Interfaces:**
- Exposes: `render_hud(player, monsters)`, `update_monster_info()`
- Requires: Player and monster objects

---

### 6. `main.py` (Entry Point)
**Responsibility:** Application entry point, initializes game engine.

## File Layout
```
/workspace/sorcerer-rogue-5326/
├── main.py           # Entry point
├── game_engine.py    # Main game loop and rendering
├── level_gen.py      # Procedural level generation
├── entities.py       # Player, Monsters, Chests, Door
├── combat.py         # Combat resolution
├── ui.py             # HUD and UI rendering
└── ARCHITECTURE.md   # This file
```

## Grid Map Specification
- Dimensions: 80 columns × 80 rows
- Tile types: `#` (wall), `.` (floor), `@` (player), `M` (monster), `C` (chest), `D` (door)
- Start position: Top-left area (0,0) or adjacent floor
- Door position: Far from start, verified reachable

## Controls
- **W**: Move up
- **A**: Move left
- **S**: Move down
- **D**: Move right

## Game Flow
1. Generate level with guaranteed path
2. Render grid and HUD
3. Handle player input
4. Check collisions (monsters, chests, door)
5. Update state (combat, HP, level progression)
6. Repeat until player wins or dies
