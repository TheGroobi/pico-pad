import time
from digitalio import DigitalInOut, Direction, Pull
import board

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

class Button:
    def __init__(self, pin: DigitalInOut, action: str):
        self.pin = pin
        self.action = action

    def press(self):
        print("Pin:", self.pin, "has been pressed")
        print("Doing action:", self.action)

    def unpress(self):
        print("Pin:", self.pin, "has been unpressed")
        print("Stopping action:", self.action)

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

def make_input(n: int):
    p = DigitalInOut(getattr(board, f"GP{n}"))
    p.direction = Direction.INPUT
    p.pull = Pull.UP
    return p

buttons = [
    Button(make_input(pin), action)
    for pin, action in pin_action_map.items()
]

def watch_buttons(buttons): 
    prev = { b.pin: True for b in buttons }
    initialized = False

    while True:
        if not initialized:
            print("watching for button presses - press a button")

        for b in buttons: 
            val = b.pin.value
            if prev[b.pin] and not val: 
                b.press()
            elif not prev[b.pin] and val: 
                b.unpress()

            prev[b.pin] = val

        initialized = True
        time.sleep(0.015)

watch_buttons(buttons)
