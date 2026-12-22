import atexit
import ctypes
import os
from ctypes import wintypes
from pathlib import Path


class FILTERKEYS(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.UINT),
        ("dwFlags", wintypes.DWORD),
        ("iWaitMSec", wintypes.UINT),
        ("iDelayMSec", wintypes.UINT),
        ("iRepeatMSec", wintypes.UINT),
        ("iBounceMSec", wintypes.UINT),
    ]


SPI_SETFILTERKEYS = 0x0033
FKF_FILTERKEYSON = 0x0001
FKF_AVAILABLE = 0x0002

EXIT_MARKER_PATH = Path.home() / ".keyhac" / "keyrate-atexit.pid"


def _apply_filterkeys(settings):
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    spi = user32.SystemParametersInfoW
    spi.argtypes = [
        wintypes.UINT,
        wintypes.UINT,
        ctypes.POINTER(FILTERKEYS),
        wintypes.UINT,
    ]
    spi.restype = wintypes.BOOL

    if not spi(SPI_SETFILTERKEYS, settings.cbSize, ctypes.byref(settings), 0):
        raise ctypes.WinError(ctypes.get_last_error())


def restore_default_keyrate():
    settings = FILTERKEYS()
    settings.cbSize = ctypes.sizeof(FILTERKEYS)
    settings.dwFlags = 0  # disable FilterKeys

    _apply_filterkeys(settings)

    try:
        EXIT_MARKER_PATH.unlink()
    except FileNotFoundError:
        pass


def register_keyrate_cleanup():
    EXIT_MARKER_PATH.parent.mkdir(parents=True, exist_ok=True)

    if EXIT_MARKER_PATH.exists():
        saved_pid = int(EXIT_MARKER_PATH.read_text(encoding="ascii"))
        if saved_pid == os.getpid():
            return  # Already registered in the same Keyhac process

    EXIT_MARKER_PATH.write_text(str(os.getpid()), encoding="ascii")
    atexit.register(restore_default_keyrate)


def set_keyrate(delay_ms: int, repeat_ms: int) -> None:
    if delay_ms < 0 or repeat_ms < 0:
        raise ValueError("delay_ms and repeat_ms must be non-negative integers.")

    register_keyrate_cleanup()

    fk = FILTERKEYS()
    fk.cbSize = ctypes.sizeof(FILTERKEYS)
    fk.dwFlags = FKF_FILTERKEYSON | FKF_AVAILABLE
    fk.iWaitMSec = 0
    fk.iDelayMSec = delay_ms
    fk.iRepeatMSec = repeat_ms
    fk.iBounceMSec = 0

    _apply_filterkeys(fk)

    print(f"Keyrate set: delay_ms={delay_ms}, repeat_ms={repeat_ms}")
