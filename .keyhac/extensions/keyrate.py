import ctypes
from ctypes import wintypes


class FILTERKEYS(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.UINT),
        ("dwFlags", wintypes.DWORD),
        ("iWaitMSec", wintypes.UINT),
        ("iDelayMSec", wintypes.UINT),
        ("iRepeatMSec", wintypes.UINT),
        ("iBounceMSec", wintypes.UINT),
    ]


SPI_GETFILTERKEYS = 0x0032
SPI_SETFILTERKEYS = 0x0033
FKF_FILTERKEYSON = 0x0001
FKF_AVAILABLE = 0x0002


def set_keyrate(delay_ms: int, repeat_ms: int) -> None:
    if delay_ms < 0 or repeat_ms < 0:
        raise ValueError("delay_ms and repeat_ms must be non-negative integers.")

    fk = FILTERKEYS()
    fk.cbSize = ctypes.sizeof(FILTERKEYS)
    fk.dwFlags = FKF_FILTERKEYSON | FKF_AVAILABLE
    fk.iWaitMSec = 0
    fk.iDelayMSec = delay_ms
    fk.iRepeatMSec = repeat_ms
    fk.iBounceMSec = 0

    user32 = ctypes.WinDLL("user32", use_last_error=True)
    spi = user32.SystemParametersInfoW
    spi.argtypes = [
        wintypes.UINT,
        wintypes.UINT,
        ctypes.POINTER(FILTERKEYS),
        wintypes.UINT,
    ]
    spi.restype = wintypes.BOOL

    if not spi(SPI_SETFILTERKEYS, 0, ctypes.byref(fk), 0):
        raise ctypes.WinError(ctypes.get_last_error())

    print(f"Keyrate set: delay_ms={delay_ms}, repeat_ms={repeat_ms}")
