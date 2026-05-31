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
      Action.A: 1,      # BTN_SOUTH
      Action.B: 2,      # BTN_EAST
      Action.Y: 4,      # BTN_NORTH
      Action.X: 5,      # BTN_WEST
      Action.MENU: 11,  # BTN_SELECT
      Action.START: 12, # BTN_START
}

# for handling cross movement
DPAD_HAT = {
      (1,0,0,0): 0,  (1,0,0,1): 1,  (0,0,0,1): 2,  (0,1,0,1): 3,
      (0,1,0,0): 4,  (0,1,1,0): 5,  (0,0,1,0): 6,  (1,0,1,0): 7,
}

DPAD = (Action.LEFT, Action.RIGHT, Action.UP, Action.DOWN)
