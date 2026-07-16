# Snake

A classic Snake game implementation in Python, built with a `tkinter`-based
graphical display. The snake moves around a grid, eats apples to grow and
score points, and must avoid walls, itself, and a bomb that periodically
explodes with an expanding shockwave.

## Gameplay

- **Move** the snake with the arrow keys (`↑` `↓` `←` `→`). The snake can't
  reverse directly into itself — only turn left or right relative to its
  current direction.
- **Apples** (green) — three are on the board at all times. Eating one adds
  its score value to your total and grows the snake by 3 segments. A new
  apple immediately respawns elsewhere.
- **Bomb** (red) — appears at a random position with a random fuse time and
  explosion radius. When the fuse runs out, it detonates into an expanding
  **shockwave** (orange) that grows outward one ring per round, using
  Manhattan distance. Touching the bomb or the shockwave ends the game.
- **Game over** — colliding with a wall, with your own body, with the bomb,
  or with its shockwave.

## Project structure

```
├── main_snake.py        # Game logic (implemented as part of this project)
├── display_game.py       # Graphical display + keyboard input (tkinter)
├── parameters_game.py    # Board size constants + random apple/bomb generators
└── README.md
```

## Requirements

```
python >= 3.10
```

No external dependencies — the display is built with `tkinter`, which ships
with the standard Python installation on most platforms. (On some Linux
distributions you may need to install it separately, e.g.
`sudo apt install python3-tk`.)

## Running the game

```bash
python3 display_game.py
```

This launches the game window and hands control to `main_snake.main_loop`.

## Implementation notes

- The snake's body is stored as a list of `(x, y)` tuples, with the head at
  index `0`. Movement inserts a new head and pops the tail each round
  (unless the snake just ate, in which case the tail is kept for a few
  rounds to simulate growth).
- The bomb's shockwave is computed each round as the set of cells whose
  Manhattan distance from the bomb's origin matches the current wave
  radius, clipped to the board's boundaries.
- Board coordinates: `(0, 0)` is the bottom-left cell; `(WIDTH-1, HEIGHT-1)`
  is the top-right cell.
