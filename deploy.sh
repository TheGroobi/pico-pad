#!/usr/bin/env bash

# mount specific to my system
udiskctl mount -b /dev/sde1 2>/dev/null

DEST=/run/media/$USER/CIRCUITPY
cp boot.py "$DEST/boot.py"
cp controller.py "$DEST/code.py"
sync
echo "Files copied! - RESET if boot.py changed"
