# Level Generation Design Document

## Overview

The level generation module (`level_gen.py`) provides automated creation of roguelike dungeon levels with guaranteed path connectivity from player start position to the door.

## Components

### LevelGenerator

Creates an 80x80 grid with walls (`#`) and floors (`.`).

**Key features:**
- Generates grid with border walls around the perimeter
- Places start position at (1,1) - top-left area
- Places door at (78,78) - bottom-right area (far from start)
- Uses iterative regeneration until valid path is found

**Algorithm:**
1. Initialize empty 80x80 grid filled with walls
2. Create floor tiles for the entire interior
3. Ensure start and door positions are floor tiles
4. Validate path exists using PathValidator
5. If no path, regenerate from step 1

### PathValidator

Validates connectivity between two points using Breadth-First Search (BFS).

**Key features:**
- BFS algorithm guarantees shortest path if one exists
- Validates tiles are within bounds and are floor tiles
- Tracks visited positions to avoid cycles

**Algorithm:**
1. Initialize queue with start position
2. While queue not empty:
   - Dequeue current position
   - If current == goal, path exists
   - For each cardinal direction neighbor:
     - If valid floor tile and not visited, enqueue
3. If queue empty and goal not reached, no path exists

## Path Validity Guarantee

The system guarantees path validity through:

1. **Regeneration loop**: LevelGenerator continues generating until PathValidator confirms a path exists
2. **BFS validation**: PathValidator exhaustively searches all reachable tiles from start
3. **Connectivity check**: Only floor tiles are traversable, walls block movement

This ensures every generated level is playable with guaranteed start-to-door accessibility.

## Usage Example

```python
generator = LevelGenerator()
grid = generator.generate()
validator = PathValidator(grid, (1, 1), (78, 78))
print(f"Path exists: {validator.has_path()}")
```

## Constraints

- Grid size: 80x80 (hardcoded)
- Start: (1,1) fixed
- Door: (78,78) fixed
- Movement: 4-directional (no diagonals)
- Tiles: `#` = wall, `.` = floor
