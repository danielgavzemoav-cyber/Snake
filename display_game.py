import time
import tkinter as tk
from typing import Optional

CELL_SIZE = 20
ROUND_DELAY_SECONDS = 0.1

VALID_COLORS = {"black", "orange", "red", "green"}
ARROW_KEYS = {"Up", "Down", "Left", "Right"}


class GameDisplay:
    """
    A class responsible for the graphical display of the Snake game
    board, and for reading keyboard input from the player.

    Do NOT modify this class, and do NOT submit this file as part of
    your solution.
    """

    def __init__(self, width: int, height: int):
        """
        Creates the game window for a board of the given size.
        :param width: the board's width, in cells.
        :param height: the board's height, in cells.
        """
        self._width = width
        self._height = height

        self._root = tk.Tk()
        self._root.title("Snake")

        self._canvas = tk.Canvas(
            self._root,
            width=width * CELL_SIZE,
            height=height * CELL_SIZE,
            bg="white",
            highlightthickness=0,
        )
        self._canvas.pack()

        self._score_label = tk.Label(self._root, text="Score: 0", font=("Arial", 14))
        self._score_label.pack()

        self._last_key: Optional[str] = None
        for key in ARROW_KEYS:
            self._root.bind(f"<{key}>", self._on_key_press)

    def _on_key_press(self, event) -> None:
        if event.keysym in ARROW_KEYS:
            self._last_key = event.keysym

    def get_key_clicked(self) -> Optional[str]:
        """
        :return: one of "Right", "Left", "Down", "Up" if the matching
        arrow key was pressed since the last call, or None if no
        arrow key was pressed.
        """
        key = self._last_key
        self._last_key = None
        return key

    def draw_cell(self, x: int, y: int, color: str) -> None:
        """
        Colors the cell at position (x, y) with the given color.
        (0, 0) is the bottom-left cell of the board.
        :param x: the cell's x coordinate.
        :param y: the cell's y coordinate.
        :param color: one of "black", "orange", "red", "green".
        """
        if not (0 <= x < self._width and 0 <= y < self._height):
            raise ValueError(f"Cell ({x}, {y}) is out of the board's bounds.")
        if color not in VALID_COLORS:
            raise ValueError(f"'{color}' is not a valid color.")

        canvas_x = x * CELL_SIZE
        canvas_y = (self._height - 1 - y) * CELL_SIZE
        self._canvas.create_rectangle(
            canvas_x, canvas_y,
            canvas_x + CELL_SIZE, canvas_y + CELL_SIZE,
            fill=color, outline="gray",
        )

    def show_score(self, val: int) -> None:
        """
        Updates the score display shown to the player.
        :param val: the current score.
        """
        self._score_label.config(text=f"Score: {val}")

    def end_round(self) -> None:
        """
        Marks the end of the current round: refreshes the window and
        waits briefly before the next round begins. Must be called
        once at the end of every round, after drawing the board.
        """
        self._root.update()
        time.sleep(ROUND_DELAY_SECONDS)
        self._canvas.delete("all")


if __name__ == "__main__":
    # Running this file launches the game: it creates the display
    # and hands control over to your main_loop implementation.
    from parameters_game import WIDTH, HEIGHT
    import main_snake

    gd = GameDisplay(WIDTH, HEIGHT)
    main_snake.main_loop(gd)
