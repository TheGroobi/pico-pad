import usb_hid

import keys
import struct
import time
import board
from digitalio import DigitalInOut, Direction, Pull
from adafruit_hid import find_device

class Controller:
    def __init__(self, devices):
        self._device = find_device(devices, usage_page=0x1, usage=0x05)
        self._buttons_state = 0
        self._report = bytearray(2)
        self._last_report = bytearray(2)
        self.reset_all()

    def press_buttons(self, *buttons):
        for b in buttons: 
            self._buttons_state |= 1 << (b - 1)
        self._send()

    def release_buttons(self, *buttons):
        for b in buttons: 
            self._buttons_state &= ~(1 << (b - 1))
        self._send()

    def release_all_buttons(self):
        self._buttons_state = 0
        self._send()

    def reset_all(self):
        self._buttons_state = 0
        self._send(always=True)

    def _send(self, always = False):
        struct.pack_into("<H", self._report, 0, self._buttons_state)
        if always or self._last_report != self._report:
            self._last_report[:] = self._report
            self._device.send_report(self._report) # ignore LSP since broken typings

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
def make_input(n: int):
    p = DigitalInOut(getattr(board, f"GP{n}"))
    p.direction = Direction.INPUT
    p.pull = Pull.UP
    return p

controller = Controller(usb_hid.devices)

buttons = [
    Button(make_input(pin), action)
    for pin, action in keys.pin_action_map.items()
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
