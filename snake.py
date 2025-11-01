import random
import os
import time
from pynput import keyboard

# Game settings
WIDTH = 20
HEIGHT = 10
INITIAL_SNAKE_LENGTH = 3
GAME_SPEED = 0.3  # seconds per frame

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class SnakeGame:
    def __init__(self):
        self.snake = []
        self.food = (0, 0)
        self.direction = RIGHT
        self.score = 0
        self.game_over = False
        self._initialize_game()

    def _initialize_game(self):
        # Initialize snake in the middle
        start_x = WIDTH // 4
        start_y = HEIGHT // 2
        self.snake = [(start_x - i, start_y) for i in range(INITIAL_SNAKE_LENGTH)]
        self._place_food()

    def _place_food(self):
        while True:
            x = random.randint(0, WIDTH - 1)
            y = random.randint(0, HEIGHT - 1)
            if (x, y) not in self.snake:
                self.food = (x, y)
                break

    def _clear_screen(self):
        # For Windows
        if os.name == 'nt':
            os.system('cls')
        # For macOS and Linux
        else:
            os.system('clear')

    def _draw(self):
        self._clear_screen()
        print("Score:", self.score)
        for y in range(HEIGHT):
            for x in range(WIDTH):
                if (x, y) == self.food:
                    print("F", end="")
                elif (x, y) in self.snake:
                    print("S", end="")
                else:
                    print(".", end="")
            print()

    def _move_snake(self):
        head_x, head_y = self.snake[0]
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)

        # Check for collision with walls
        if not (0 <= new_head[0] < WIDTH and 0 <= new_head[1] < HEIGHT):
            self.game_over = True
            return

        # Check for collision with self
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        # Check if food was eaten
        if new_head == self.food:
            self.score += 1
            self._place_food()
        else:
            self.snake.pop() # Remove tail if no food eaten

    def change_direction(self, new_direction):
        # Prevent reversing direction
        if (new_direction == UP and self.direction == DOWN) or \
           (new_direction == DOWN and self.direction == UP) or \
           (new_direction == LEFT and self.direction == RIGHT) or \
           (new_direction == RIGHT and self.direction == LEFT):
            return
        self.direction = new_direction

    def run(self):
        while not self.game_over:
            self._draw()
            self._move_snake()
            time.sleep(GAME_SPEED)

        self._clear_screen()
        print("Game Over! Your score:", self.score)

def on_press(key):
    global game
    try:
        if key == keyboard.Key.up:
            game.change_direction(UP)
        elif key == keyboard.Key.down:
            game.change_direction(DOWN)
        elif key == keyboard.Key.left:
            game.change_direction(LEFT)
        elif key == keyboard.Key.right:
            game.change_direction(RIGHT)
    except AttributeError:
        pass

if __name__ == "__main__":
    game = SnakeGame()
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    try:
        game.run()
    finally:
        listener.stop()
