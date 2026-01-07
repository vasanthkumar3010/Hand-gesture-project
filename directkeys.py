import ctypes

SendInput = ctypes.windll.user32.SendInput

# SCAN CODES (NOT VK codes)
right_pressed = 0x48   # Up Arrow (Accelerate)
left_pressed  = 0x4B   # Left Arrow (Brake)

PUL = ctypes.POINTER(ctypes.c_ulong)

class KeyBdInput(ctypes.Structure):
    _fields_ = [
        ("wVk", ctypes.c_ushort),
        ("wScan", ctypes.c_ushort),
        ("dwFlags", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
        ("dwExtraInfo", PUL)
    ]

class Input_I(ctypes.Structure):
    _fields_ = [("ki", KeyBdInput)]

class Input(ctypes.Structure):
    _fields_ = [
        ("type", ctypes.c_ulong),
        ("ii", Input_I)
    ]

def PressKey(scan_code):
    extra = ctypes.c_ulong(0)
    ii = Input_I()
    # KEYEVENTF_SCANCODE = 0x0008
    ii.ki = KeyBdInput(0, scan_code, 0x0008, 0, ctypes.pointer(extra))
    command = Input(1, ii)
    SendInput(1, ctypes.pointer(command), ctypes.sizeof(command))

def ReleaseKey(scan_code):
    extra = ctypes.c_ulong(0)
    ii = Input_I()
    # KEYEVENTF_KEYUP = 0x0002 | SCANCODE = 0x0008
    ii.ki = KeyBdInput(0, scan_code, 0x0008 | 0x0002, 0, ctypes.pointer(extra))
    command = Input(1, ii)
    SendInput(1, ctypes.pointer(command), ctypes.sizeof(command))

