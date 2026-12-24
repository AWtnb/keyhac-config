def setup(_keymap) -> None:
    global keymap  # ty: ignore[unresolved-global]
    keymap = _keymap


def get_status() -> bool | None:
    return keymap.get_ime_status()


def set_status(status: bool) -> bool:
    return keymap.set_ime_status(status)


TOGGLE_IME_KEY = "(243)"
KANA_KEY = "C-J"
KATAKANA_KEY = "C-I"
HALF_KATAKANA_KEY = "C-O"
LATIN_KEY = "S-L"
CANCEL_KEY = "Esc"
RE_CONV_KEY = "LWin-Slash"
AVVREV_KEY = "Slash"
CONV_START_KEY = "S-0"
AFFIX_KEY = "S-Period"


def enable_ime() -> bool:
    status = get_status()
    if status is None:
        return False
    if status:
        return True
    return set_status(True)


def disable_ime() -> bool:
    status = get_status()
    if status is None:
        return False
    if status:
        return set_status(False)
    return True


def _send_under_skk(*seq: str) -> bool:
    """
    IMEを有効にしてキー入力でSKKを初期化する
    """
    if enable_ime():
        with keymap.get_input_context() as ctx:
            for key in (KANA_KEY, *seq):
                ctx.send_key(key)
        return True
    return False


def turn_off_skk() -> bool:
    return _send_under_skk(TOGGLE_IME_KEY)


def to_skk_kana() -> bool:
    return _send_under_skk()


def to_skk_latin() -> bool:
    return _send_under_skk(LATIN_KEY)


def to_skk_abbrev() -> bool:
    return _send_under_skk(AVVREV_KEY)


def to_skk_kata() -> bool:
    return _send_under_skk(KATAKANA_KEY)


def to_skk_half_kata() -> bool:
    return _send_under_skk(HALF_KATAKANA_KEY)


def start_skk_conv() -> bool:
    return _send_under_skk(CONV_START_KEY)


def reconvert_with_skk() -> bool:
    return _send_under_skk(RE_CONV_KEY, CANCEL_KEY)
