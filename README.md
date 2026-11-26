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
