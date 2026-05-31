# pico-stuff - CircuitPython HID Gamepad

A USB HID game controller built on a **Raspberry Pi Pico W** running **CircuitPython**.
10 physical buttons: a D-pad (exposed as a proper POV **hat switch**) plus A/B/X/Y and
Start/Menu (standard gamepad buttons). Recognized as a normal controller by the Linux
kernel, SDL, and Steam.

## Hardware

- Raspberry Pi Pico W, CircuitPython 10.x
- 10 momentary buttons, each wired between a GPIO and **GND** (internal pull-ups, so
  pressed = pin reads low)

## Layout

```
boot.py        Registers the USB HID gamepad device (report descriptor).
               Runs ONCE at power-on - changes need a hard reset, not a reload.
controller.py  Main program. Reads pins, debounces edges, sends HID reports.
               Deployed to the board as code.py.
keys.py        Action names, GPIO->action map, button numbering, d-pad->hat table.
deploy.sh      Copies boot.py + controller.py(->code.py) + keys.py to CIRCUITPY.
lib/           adafruit_hid library (must live on the board).
typings/       CircuitPython stubs for the editor/LSP only (gitignored).
```

## Pin → control mapping

| GPIO | Control | Host sees |
|------|---------|-----------|
| GP15 | D-Pad Up    | Hat Y −1 |
| GP17 | D-Pad Down  | Hat Y +1 |
| GP16 | D-Pad Left  | Hat X −1 |
| GP14 | D-Pad Right | Hat X +1 |
| GP19 | A | BTN_SOUTH |
| GP9  | B | BTN_EAST  |
| GP18 | X | BTN_WEST  |
| GP11 | Y | BTN_NORTH |
| GP13 | Start | BTN_START  |
| GP12 | Menu  | BTN_SELECT |

## Deploy

The board's `CIRCUITPY` drive must be mounted (`deploy.sh` mounts `/dev/sde1`).

```sh
./deploy.sh
```

Then **tap RESET on the Pico** if `boot.py` changed - USB descriptor changes only take
effect on a hard reset (a `code.py` reload is not enough).

## Test

```sh
sudo evtest                 # pick "Raspberry Pi Pico W"
```

Press buttons → `BTN_*` events; D-pad → `ABS_HAT0X` / `ABS_HAT0Y` (−1/0/+1).
Or use a browser gamepad tester, or Steam → Controller settings.

## How it works

`boot.py` declares a HID report descriptor: 12 button bits + a 4-bit hat (one 2-byte
report, ID 4). `controller.py` polls the pins every ~15 ms; face/menu buttons set their
bit via `press_buttons`, while the four D-pad directions are combined into a single hat
value (so diagonals work) and sent as the hat field. Reports are only transmitted when
the state actually changes.
