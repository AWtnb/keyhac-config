def setup(_keymap) -> None:
    global keymap  # ty: ignore[unresolved-global]
    keymap = _keymap


def get_status() -> bool | None:
    return keymap.get_ime_status()


def set_status(status: bool) -> bool:
    return keymap.set_ime_status(status)


SKK_TOGGLE_IME = "(243)"
SKK_KANA = "C-J"
SKK_KATAKANA = "C-I"
SKK_HALF_KATA = "C-O"
SKK_LATIN = "S-L"
SKK_CANCEL = "Esc"
SKK_RE_CONV = "LWin-Slash"
SKKK_AVVREV = "Slash"
SKK_CONV_START = "S-0"
SKK_AFFIX = "S-Period"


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
            for key in (SKK_KANA, *seq):
                ctx.send_key(key)
        return True
    return False


def turn_off_skk() -> bool:
    return _send_under_skk(SKK_TOGGLE_IME)


def to_skk_kana() -> bool:
    return _send_under_skk()


def to_skk_latin() -> bool:
    return _send_under_skk(SKK_LATIN)


def to_skk_abbrev() -> bool:
    return _send_under_skk(SKKK_AVVREV)


def to_skk_kata() -> bool:
    return _send_under_skk(SKK_KATAKANA)


def to_skk_half_kata() -> bool:
    return _send_under_skk(SKK_HALF_KATA)


def start_skk_conv() -> bool:
    return _send_under_skk(SKK_CONV_START)


def reconvert_with_skk() -> bool:
    return _send_under_skk(SKK_RE_CONV, SKK_CANCEL)
