from typing import Tuple

from display_game import GameDisplay
from parameters_game import get_random_bomb_data, get_random_apple_data, WIDTH, HEIGHT


def main_loop(gd: GameDisplay) -> None:
    DELTA = {"Right": (1, 0), "Left": (-1, 0), "Up": (0, 1), "Down": (0, -1)}
    snake = [(10,10),(10,9),(10,8)]
    for k in snake:
        snake_x, snake_y = k
        gd.draw_cell(snake_x, snake_y, "black")

    bomb_x , bomb_y, bomb_radius, bomb_timer = get_random_bomb_data()
    while (bomb_x, bomb_y) in snake:
        bomb_x, bomb_y, bomb_radius, bomb_timer = get_random_bomb_data()
    gd.draw_cell(bomb_x,bomb_y,"red")
    apple_x1, apple_y1, apple_score1 = get_random_apple_data()
    while (apple_x1, apple_y1) in snake or (apple_x1, apple_y1) == (bomb_x, bomb_y):
        apple_x1, apple_y1, apple_score1 = get_random_apple_data()


    apple_x2, apple_y2, apple_score2 = get_random_apple_data()
    while (apple_x2, apple_y2) in snake or (apple_x2, apple_y2) == (bomb_x, bomb_y):
        apple_x2, apple_y2, apple_score2 = get_random_apple_data()
    apple_x3, apple_y3, apple_score3 = get_random_apple_data()
    while (apple_x3, apple_y3) in snake or (apple_x3, apple_y3) == (bomb_x, bomb_y):
        apple_x3, apple_y3, apple_score3 = get_random_apple_data()

    score = 0
    time_apple = 0

    gd.draw_cell(apple_x1,apple_y1,"green")
    gd.draw_cell(apple_x2,apple_y2,"green")
    gd.draw_cell(apple_x3,apple_y3,"green")
    direction_name = "Up"
    direction = (0,1)
    wave = []
    gd.end_round()



    """
    The main entry point for your Snake implementation.
    This function is called once, and is expected to run the entire
    game from start to finish.
    :param gd: the GameDisplay object used to draw the board and
    read keyboard input.
    """
    # TODO: initialize your objects here (snake, apples, bomb, score...)
    while True:
        if time_apple > 0:
            time_apple -= 1
        if bomb_timer > -bomb_radius:
            bomb_timer -= 1
        #snake movement
        head = snake[0]
        head_x, head_y = head
        key = gd.get_key_clicked()
        if key is not None:
            if direction == (0,1) and key != "Down" or direction == (0,-1) and key != "Up" or direction == (1,0) and key != "Left" or direction == (-1,0) and key != "Right":
                direction = DELTA[key]

        dx, dy = direction
        if time_apple == 0:
            snake.pop()
        snake = snake[::-1]
        snake.append((head_x + dx, head_y + dy))
        snake = snake[::-1]
        head = snake[0]
        head_x, head_y = head
        if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
            gd.end_round()
            break
        elif head in snake[1:]:
            gd.end_round()
            break
        if head_x == bomb_x and head_y == bomb_y:
            gd.end_round()
            break
        if bomb_timer <= 0:
            wave = []
            for i in range(WIDTH):
                for j in range(HEIGHT):
                    if (abs(i - bomb_x) + abs(j - bomb_y)) == -bomb_timer:
                        wave.append((i, j))
            game_over = False
            for k in wave:
                if k in snake:
                    game_over = True
                    gd.end_round()
                    break


                if k == (apple_x1, apple_y1):
                    while (apple_x1, apple_y1) in snake or (apple_x1, apple_y1) == (bomb_x, bomb_y) or (apple_x1,apple_y1) in wave:
                        apple_x1, apple_y1, apple_score1 = get_random_apple_data()

                if k == (apple_x2, apple_y2):
                    while (apple_x2, apple_y2) in snake or (apple_x2, apple_y2) == (bomb_x, bomb_y) or (apple_x2,apple_y2) in wave:
                        apple_x2, apple_y2, apple_score2 = get_random_apple_data()

                if k == (apple_x3, apple_y3):
                    while (apple_x3, apple_y3) in snake or (apple_x3, apple_y3) == (bomb_x, bomb_y) or (apple_x3,apple_y3) in wave:
                        apple_x3, apple_y3, apple_score3 = get_random_apple_data()
            if game_over:
                break
            if bomb_x - bomb_timer >= WIDTH or bomb_x + bomb_timer < 0 or bomb_y - bomb_timer >= HEIGHT or bomb_y + bomb_timer < 0:
                bomb_timer = -bomb_radius

        if bomb_timer == -bomb_radius:
            bomb_x, bomb_y, bomb_radius, bomb_timer = get_random_bomb_data()
            wave = []
            while (bomb_x, bomb_y) in snake or (bomb_x,bomb_y) == (apple_x1, apple_y1)or (bomb_x,bomb_y) == (apple_x2, apple_y2) or (bomb_x,bomb_y) == (apple_x3, apple_y3):
                bomb_x, bomb_y, bomb_radius, bomb_timer = get_random_bomb_data()
                wave = []

        if head_x == apple_x1 and head_y == apple_y1:
            score +=apple_score1
            time_apple += 4
            while (apple_x1, apple_y1) in snake or (apple_x1, apple_y1) == (bomb_x, bomb_y) or (apple_x1,apple_y1) in wave:
                apple_x1, apple_y1, apple_score1 = get_random_apple_data()

        if head_x == apple_x2 and head_y == apple_y2:
            score +=apple_score2
            time_apple += 4
            while (apple_x2, apple_y2) in snake or (apple_x2, apple_y2) == (bomb_x, bomb_y) or (apple_x2,apple_y2) in wave:
                apple_x2, apple_y2, apple_score2 = get_random_apple_data()

        if head_x == apple_x3 and head_y == apple_y3:
            score +=apple_score3
            time_apple += 4
            while (apple_x3, apple_y3) in snake or (apple_x3, apple_y3) == (bomb_x, bomb_y) or (apple_x3,apple_y3) in wave:
                apple_x3, apple_y3, apple_score3 = get_random_apple_data()

        ## board painting
        ##snake
        for k in snake:
            snake_x, snake_y = k
            gd.draw_cell(snake_x,snake_y,"black")
        ## apple
        gd.draw_cell(apple_x1,apple_y1,"green")
        gd.draw_cell(apple_x2,apple_y2,"green")
        gd.draw_cell(apple_x3,apple_y3,"green")
        ## bomb
        if bomb_timer > 0:
            gd.draw_cell(bomb_x,bomb_y,"red")
        else:
            for k in wave:
                wave_x, wave_y = k
                gd.draw_cell(wave_x,wave_y,"orange")
        ##score
        gd.show_score(score)








        # TODO: 1. Check key presses (gd.get_key_clicked)
        # TODO: 2. Update the position/state of your objects for this round
        # TODO: 3. Draw the board (gd.draw_cell for every relevant cell)

        gd.end_round()

        # TODO: break out of the loop when the game ends (self-collision,
        # wall collision, or bomb/shockwave collision)
