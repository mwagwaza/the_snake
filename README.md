# The Snake Game — «Изгиб Питона»

A classic Snake game implemented in Python with Pygame. The snake moves on a
grid, eats apples to grow, wraps around the screen edges, and resets when it
runs into itself.

## Features

- Object-oriented design: a base `GameObject` class extended by `Apple` and `Snake`
- Grid-based movement with screen-edge wrapping
- Random apple spawning (never inside the snake)
- Snake growth on eating an apple
- Self-collision detection that resets the game
- Separate input handling, game-object classes, and game loop

## Requirements

- Python 3.10+
- [pygame-ce](https://pypi.org/project/pygame-ce/) (a drop-in replacement for
  `pygame`; the code still uses `import pygame`)

## Installation

Create and activate a virtual environment, then install dependencies:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

If requirements.txt is unavailable, install directly:

```bash
pip install pygame-ce
```

## Running the Game

```bash
python the_snake.py
```

A 480×480 window opens. The snake starts in the center and moves to the right.

## Controls
Key	Action
Arrow Up	Move up
Arrow Down	Move down
Arrow Left	Move left
Arrow Right	Move right
Escape	Quit the game
The snake cannot reverse directly into itself: pressing the opposite
direction of the current movement is ignored.

## Rules
Each apple eaten adds one segment to the snake and respawns the apple at a
new random grid cell.

The screen wraps: leaving one edge re-enters from the opposite edge.

Running the head into the snake's own body resets the snake to the center.

## Project Structure

```text
the_snake/
├── tests/               # Test directory (empty placeholders in this copy)
├── venv/                # Virtual environment (not tracked by Git)
├── .gitignore
├── LICENSE
├── README.md
├── pytest.ini
├── requirements.txt
├── setup.cfg
└── the_snake.py         # Main game code
```

## Architecture
- **`GameObject`** — base class holding `body_color` and `position`, with a
  shared `draw_cell` helper and an abstract `draw` method.
- **`Apple`** — inherits `GameObject`; places itself at a random grid cell and
  draws itself.
- **`Snake`** — inherits `GameObject`; manages a list of occupied cells
  (`positions`), its current and queued direction, movement, growth, drawing,
  and resetting.
- **`handle_keys`** — processes Pygame events and queues direction changes.
- **`main`** — initializes Pygame, runs the game loop (input → update → draw),
  and handles apple consumption.

## Configuration

Game constants are defined at the top of `the_snake.py`:

| Constant        | Default | Meaning                 |
|-----------------|---------|-------------------------|
| `SCREEN_WIDTH`  | 480     | Window width in pixels  |
| `SCREEN_HEIGHT` | 480     | Window height in pixels |
| `GRID_SIZE`     | 20      | Cell size in pixels     |
| `SPEED`         | 10      | Game ticks per second   |

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE)
file for details.
