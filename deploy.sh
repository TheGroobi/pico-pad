#!/usr/bin/env bash

# mount specific to my system (no-op if already mounted)
udisksctl mount -b /dev/sde1 2>/dev/null

DEST=/run/media/$USER/CIRCUITPY
if [ ! -d "$DEST" ]; then
    echo "error: $DEST not mounted - is the Pico plugged in?" >&2
    exit 1
fi

cp boot.py "$DEST/boot.py" || exit 1
cp controller.py "$DEST/code.py" || exit 1
cp keys.py "$DEST/keys.py" || exit 1
sync
echo "Files copied! - RESET if boot.py changed"
