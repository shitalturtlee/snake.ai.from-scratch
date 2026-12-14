def get_state(snake, direction, food):
    head = snake[0]

    # Work out which absolute directions are straight / right / left of the snake
    idx = CLOCKWISE.index(direction)
    straight = CLOCKWISE[idx]
    right    = CLOCKWISE[(idx + 1) % 4]
    left     = CLOCKWISE[(idx - 1) % 4]

    def danger(d):
        dx, dy = DIRECTIONS[d]
        point = (head[0] + dx, head[1] + dy)
        return hits_wall(point) or point in snake

    state = [
        danger(straight), danger(right), danger(left),
        direction == "UP", direction == "DOWN",
        direction == "LEFT", direction == "RIGHT",
        food[0] < head[0],   # food is to the left
        food[0] > head[0],   # food is to the right
        food[1] < head[1],   # food is above
        food[1] > head[1],   # food is below
    ]
    return np.array(state, dtype=int)
if __name__ == "__main__":
    snake, direction, food, score = reset_game()
    food = (7, 5)
    print(get_state(snake, direction, food))
