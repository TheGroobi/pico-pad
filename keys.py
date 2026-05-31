class Action:
    UP = "D-Pad Up"
    DOWN = "D-Pad Down"
    LEFT = "D-Pad Left"
    RIGHT = "D-Pad Right"
    START = "Start"
    MENU = "Menu"
    X = "X"
    Y = "Y"
    A = "A"
    B = "B"

pin_action_map = {
    14: Action.RIGHT,
    15: Action.UP,
    16: Action.LEFT,
    17: Action.DOWN,
    18: Action.X,
    19: Action.A,
    9: Action.B,
    11: Action.Y,
    13: Action.START,
    12: Action.MENU
}

# map matches boot.py bytes
button_map = {
    Action.UP: 1,
    Action.DOWN: 2,
    Action.LEFT: 3,
    Action.RIGHT: 4,
    Action.A: 5,
    Action.B: 6,
    Action.X: 7,
    Action.Y: 8,
    Action.START: 9,
    Action.MENU: 10,
}
