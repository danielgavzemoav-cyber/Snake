import random

# Board dimensions (number of cells)
WIDTH = 20
HEIGHT = 20

# Ranges used to randomize apple scores
_MIN_APPLE_SCORE = 1
_MAX_APPLE_SCORE = 5

# Ranges used to randomize bomb explosion radius and time-to-explosion
_MIN_BOMB_RADIUS = 1
_MAX_BOMB_RADIUS = 4
_MIN_BOMB_TIME = 2
_MAX_BOMB_TIME = 6


def get_random_apple_data():
    """
    Randomizes the data for a new apple.
    :return: a tuple (x, y, score) - a random position on the board
    and the score value this apple provides.
    """
    x = random.randint(0, WIDTH - 1)
    y = random.randint(0, HEIGHT - 1)
    score = random.randint(_MIN_APPLE_SCORE, _MAX_APPLE_SCORE)
    return x, y, score


def get_random_bomb_data():
    """
    Randomizes the data for a new bomb.
    :return: a tuple (x, y, radius, time) - a random position on the
    board, the explosion radius, and the number of rounds until the
    bomb explodes.
    """
    x = random.randint(0, WIDTH - 1)
    y = random.randint(0, HEIGHT - 1)
    radius = random.randint(_MIN_BOMB_RADIUS, _MAX_BOMB_RADIUS)
    time_to_explode = random.randint(_MIN_BOMB_TIME, _MAX_BOMB_TIME)
    return x, y, radius, time_to_explode
