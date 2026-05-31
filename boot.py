import usb_hid

# Minimal gamepad: 10 digital buttons, no analog axes.
# Buttons map (set in controller.py): 1=D-Pad Up, 2=Down, 3=Left, 4=Right,
# 5=A, 6=B, 7=X, 8=Y, 9=Start, 10=Menu.
GAMEPAD_REPORT_DESCRIPTOR = bytes((
    0x05, 0x01,  # Usage Page (Generic Desktop Ctrls)
    0x09, 0x05,  # Usage (Game Pad)
    0xA1, 0x01,  # Collection (Application)
    0x85, 0x04,  #   Report ID (4)
    0x05, 0x09,  #   Usage Page (Button)
    0x19, 0x01,  #   Usage Minimum (Button 1)
    0x29, 0x0A,  #   Usage Maximum (Button 10)
    0x15, 0x00,  #   Logical Minimum (0)
    0x25, 0x01,  #   Logical Maximum (1)
    0x75, 0x01,  #   Report Size (1)
    0x95, 0x0A,  #   Report Count (10)
    0x81, 0x02,  #   Input (Data,Var,Abs) -- 10 button bits
    0x75, 0x01,  #   Report Size (1)
    0x95, 0x06,  #   Report Count (6)
    0x81, 0x03,  #   Input (Const,Var,Abs) -- 6 bits padding to fill 2 bytes
    0xC0,        # End Collection
))

gamepad = usb_hid.Device(
    report_descriptor=GAMEPAD_REPORT_DESCRIPTOR,
    usage_page=0x01,           # Generic Desktop Control
    usage=0x05,                # Gamepad
    report_ids=(4,),           # Descriptor uses report ID 4.
    in_report_lengths=(2,),    # 10 buttons + 6 pad bits = 2 bytes.
    out_report_lengths=(0,),   # It does not receive any reports.
)

usb_hid.enable(
    (usb_hid.Device.KEYBOARD,
     gamepad)
)
