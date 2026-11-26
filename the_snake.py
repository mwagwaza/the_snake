import random
import pygame

# --- Constants ---
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 480
GRID_SIZE = 20
SCREEN_CENTER = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

# Colors
BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (255, 255, 255)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)

# Directions (dx, dy)
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Speed
SPEED = 10

# Screen setup
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Изгиб Питона')
clock = pygame.time.Clock()


class GameObject:
    """Base class for game objects."""

    def __init__(self, body_color):
        self.body_color = body_color
        self.position = SCREEN_CENTER

    def draw(self, surface):
        """Draw the object. Must be overridden."""
        raise NotImplementedError

    def draw_cell(self, surface, position, color):
        """Helper to draw a single grid cell."""
        rect = pygame.Rect(position[0], position[1], GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(surface, color, rect)


class Apple(GameObject):
    """The apple the snake eats."""

    def __init__(self, body_color=APPLE_COLOR):
        super().__init__(body_color)
        self.randomize_position()

    def randomize_position(self):
        """Place the apple randomly on the grid."""
        self.position = (
            random.randrange(0, SCREEN_WIDTH, GRID_SIZE),
            random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
        )

    def draw(self, surface):
        self.draw_cell(surface, self.position, self.body_color)


class Snake(GameObject):
    """The player-controlled snake."""

    def __init__(self, body_color=SNAKE_COLOR):
        super().__init__(body_color)
        self.reset()

    def reset(self):
        """Reset snake to starting state."""
        self.positions = [SCREEN_CENTER]
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def get_head_position(self):
        return self.positions[0]

    def update_direction(self):
        """Apply the queued direction change."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self, grow=False):
        """Move the snake one grid cell."""
        head_x, head_y = self.get_head_position()
        dx, dy = self.direction
        new_x = (head_x + dx * GRID_SIZE) % SCREEN_WIDTH
        new_y = (head_y + dy * GRID_SIZE) % SCREEN_HEIGHT
        new_head = (new_x, new_y)

        # Self-collision check (ignore the tail, which will move away)
        if new_head in self.positions[:-1]:
            self.reset()
            return

        self.positions.insert(0, new_head)

        if grow:
            self.last = None
        else:
            self.last = self.positions.pop()

    def draw(self, surface):
        # Erase the old tail
        if self.last:
            self.draw_cell(surface, self.last, BOARD_BACKGROUND_COLOR)

        # Draw body
        for position in self.positions:
            self.draw_cell(surface, position, self.body_color)

        # Draw head with a border
        head = self.get_head_position()
        self.draw_cell(surface, head, BORDER_COLOR)


def handle_keys(snake):
    """Process keyboard input."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake.direction != DOWN:
                snake.next_direction = UP
            elif event.key == pygame.K_DOWN and snake.direction != UP:
                snake.next_direction = DOWN
            elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                snake.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                snake.next_direction = RIGHT
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                raise SystemExit


def main():
    """Main game loop."""
    pygame.init()
    snake = Snake()
    apple = Apple()

    while True:
        clock.tick(SPEED)
        handle_keys(snake)
        snake.update_direction()

        # Check if the apple will be eaten on this move
        head = snake.get_head_position()
        dx, dy = snake.direction
        next_head = (
            (head[0] + dx * GRID_SIZE) % SCREEN_WIDTH,
            (head[1] + dy * GRID_SIZE) % SCREEN_HEIGHT
        )
        grow = (next_head == apple.position)

        snake.move(grow=grow)

        if grow:
            apple.randomize_position()
            # Prevent apple spawning inside the snake
            while apple.position in snake.positions:
                apple.randomize_position()

        screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw(screen)
        snake.draw(screen)
        pygame.display.update()


if __name__ == '__main__':
    main()