import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 300, 600
BLOCK_SIZE = 30

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)

# Shapes
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[1, 1, 0], [0, 1, 1]],  # S
    [[0, 1, 1], [1, 1, 0]],  # Z
    [[1, 0, 0], [1, 1, 1]],  # L
    [[0, 0, 1], [1, 1, 1]],  # J
]


class Tetris:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tetris")
        self.clock = pygame.time.Clock()
        self.grid = [
            [0 for _ in range(WIDTH // BLOCK_SIZE)] for _ in range(HEIGHT // BLOCK_SIZE)
        ]
        self.current_piece = self.new_piece()
        self.game_over = False

    def new_piece(self):
        return {"shape": random.choice(SHAPES), "x": 3, "y": 0}

    def draw_grid(self):
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if self.grid[y][x]:
                    pygame.draw.rect(
                        self.screen,
                        GRAY,
                        (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE),
                    )

    def draw_piece(self, piece):
        for y, row in enumerate(piece["shape"]):
            for x, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(
                        self.screen,
                        WHITE,
                        (
                            (piece["x"] + x) * BLOCK_SIZE,
                            (piece["y"] + y) * BLOCK_SIZE,
                            BLOCK_SIZE,
                            BLOCK_SIZE,
                        ),
                    )

    def move(self, dx):
        new_x = self.current_piece["x"] + dx
        if self.can_move(new_x, self.current_piece["y"]):
            self.current_piece["x"] = new_x

    def rotate(self):
        rotated = list(zip(*self.current_piece["shape"][::-1]))
        rotated = [list(row) for row in rotated]
        if self.can_move(self.current_piece["x"], self.current_piece["y"], rotated):
            self.current_piece["shape"] = rotated

    def can_move(self, x, y, shape=None):
        if shape is None:
            shape = self.current_piece["shape"]
        for y1, row in enumerate(shape):
            for x1, cell in enumerate(row):
                if cell:
                    nx = x + x1
                    ny = y + y1
                    if (
                        nx < 0
                        or nx >= len(self.grid)
                        or ny >= len(self.grid)
                        or (ny >= 0 and self.grid[ny][nx])
                    ):
                        return False
        return True

    def lock_piece(self):
        for y, row in enumerate(self.current_piece["shape"]):
            for x, cell in enumerate(row):
                if cell:
                    self.grid[self.current_piece["y"] + y][
                        self.current_piece["x"] + x
                    ] = 1
        self.clear_lines()
        self.current_piece = self.new_piece()
        if not self.can_move(self.current_piece["x"], self.current_piece["y"]):
            self.game_over = True

    def clear_lines(self):
        lines_cleared = 0
        for i in range(len(self.grid) - 1, -1, -1):  # Start from bottom to top
            if all(cell != 0 for cell in self.grid[i]):  # Check if line is full
                lines_cleared += 1
                del self.grid[i]  # Remove the full line
                self.grid.insert(0, [0 for _ in range(len(self.grid))])  # Add empty row at top
        return lines_cleared

    def run(self):
        while not self.game_over:
            self.screen.fill(BLACK)
            self.draw_grid()
            self.draw_piece(self.current_piece)
            pygame.display.update()
            self.clock.tick(5)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.game_over = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.move(-1)
                    if event.key == pygame.K_RIGHT:
                        self.move(1)
                    if event.key == pygame.K_DOWN:
                        self.move(0)
                    if event.key == pygame.K_UP:
                        self.rotate()

            if self.can_move(self.current_piece["x"], self.current_piece["y"] + 1):
                self.current_piece["y"] += 1
            else:
                self.lock_piece()

        pygame.quit()


if __name__ == "__main__":
    game = Tetris()
    game.run()