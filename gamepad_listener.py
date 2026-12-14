#!/usr/bin/env python3
"""Pure-Python Linux evdev (/dev/input/event*) gamepad listener with js* fallback."""
import fcntl
import glob
import select
import struct
import time

# Linux input_event: struct timeval (16 bytes on 64-bit) + type (H) + code (H) + value (i) = 24 bytes
EVENT_FMT = "llHHi"
EVENT_SIZE = struct.calcsize(EVENT_FMT)

EV_KEY = 0x01
EV_ABS = 0x03

# Standard Linux evdev gamepad button codes (used by KDE, SDL, xpad, hid-playstation, etc.)
EVDEV_BTN_MAP = {
    304: "A",       # BTN_SOUTH
    305: "B",       # BTN_EAST
    307: "Y",       # BTN_NORTH
    308: "X",       # BTN_WEST
    310: "LB",      # BTN_TL
    311: "RB",      # BTN_TR
    312: "LT",      # BTN_TL2
    313: "RT",      # BTN_TR2
    314: "SELECT",  # BTN_SELECT (Back / Share / Create)
    315: "START",   # BTN_START (Menu / Options)
    316: "HOME",    # BTN_MODE (Guide / PS / Xbox)
    317: "L3",      # BTN_THUMBL
    318: "R3",      # BTN_THUMBR
    544: "UP",      # BTN_DPAD_UP
    545: "DOWN",    # BTN_DPAD_DOWN
    546: "LEFT",    # BTN_DPAD_LEFT
    547: "RIGHT",   # BTN_DPAD_RIGHT
}

ABS_X = 0x00
ABS_Y = 0x01
ABS_Z = 0x02
ABS_RZ = 0x05
ABS_HAT0X = 0x10
ABS_HAT0Y = 0x11

STICK_DEADZONE = 16000
TRIGGER_THRESHOLD = 128


def is_gamepad_evdev(fd):
    """Check via EVIOCGBIT(EV_KEY) if the device reports BTN_SOUTH (304)."""
    # _IOC(2, 'E', 0x20 + EV_KEY, 96) = 0x80604521
    try:
        buf = bytearray(96)
        fcntl.ioctl(fd, 0x80604521, buf)
        return bool(buf[304 // 8] & (1 << (304 % 8)))
    except OSError:
        return False


def scan_evdev(fds):
    for dev in sorted(glob.glob("/dev/input/event*")):
        if dev in fds:
            continue
        try:
            f = open(dev, "rb")
            if is_gamepad_evdev(f.fileno()):
                fds[dev] = f
            else:
                f.close()
        except OSError:
            pass


def main():
    fds = {}
    abs_state = {}
    last_scan = 0.0
    has_joystick = None

    while True:
        now = time.time()
        if now - last_scan > 2.0:
            scan_evdev(fds)
            last_scan = now

        current_has_joystick = len(fds) > 0
        if current_has_joystick != has_joystick:
            has_joystick = current_has_joystick
            print(f"CONNECTED:{'true' if has_joystick else 'false'}", flush=True)

        if not fds:
            time.sleep(1.0)
            continue

        ready, _, _ = select.select(list(fds.values()), [], [], 1.0)
        for f in ready:
            try:
                ev_buf = f.read(EVENT_SIZE)
                if not ev_buf or len(ev_buf) < EVENT_SIZE:
                    raise OSError("EOF")

                _sec, _usec, ev_type, code, value = struct.unpack(EVENT_FMT, ev_buf)
                btn_name = None

                if ev_type == EV_KEY and value == 1:
                    btn_name = EVDEV_BTN_MAP.get(code, f"BTN_{code}")
                elif ev_type == EV_ABS:
                    fno = f.fileno()
                    if code == ABS_HAT0X:
                        if value == -1:
                            btn_name = "LEFT"
                        elif value == 1:
                            btn_name = "RIGHT"
                    elif code == ABS_HAT0Y:
                        if value == -1:
                            btn_name = "UP"
                        elif value == 1:
                            btn_name = "DOWN"
                    elif code in (ABS_Z, ABS_RZ):
                        key = (fno, code)
                        pressed = value > TRIGGER_THRESHOLD
                        if pressed and not abs_state.get(key, False):
                            btn_name = "LT" if code == ABS_Z else "RT"
                        abs_state[key] = pressed
                    elif code in (ABS_X, ABS_Y):
                        pos_key = (fno, code, 1)
                        neg_key = (fno, code, -1)
                        is_pos = value > STICK_DEADZONE
                        is_neg = value < -STICK_DEADZONE
                        if is_pos and not abs_state.get(pos_key, False):
                            btn_name = "RIGHT" if code == ABS_X else "DOWN"
                        elif is_neg and not abs_state.get(neg_key, False):
                            btn_name = "LEFT" if code == ABS_X else "UP"
                        abs_state[pos_key] = is_pos
                        abs_state[neg_key] = is_neg

                if btn_name:
                    print(f"ACTION:{btn_name}", flush=True)
            except OSError:
                for dev, fd in list(fds.items()):
                    if fd == f:
                        try:
                            fd.close()
                        except OSError:
                            pass
                        del fds[dev]
                        break


if __name__ == "__main__":
    main()
