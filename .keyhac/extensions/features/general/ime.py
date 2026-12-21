from lib import skk


def bind(_keymap, kt) -> None:
    for key, func in {
        "U1-J": skk.to_skk_kana,
        "U0-F7": skk.to_skk_kata,
        "U0-O": skk.to_skk_half_kata,
        "U0-F8": skk.to_skk_half_kata,
        "U0-F": skk.disable_ime,
        "LS-U0-F": skk.to_skk_kana,
        "S-U1-J": skk.to_skk_latin,
        "U1-I": skk.reconvert_with_skk,
        "O-(236)": skk.to_skk_abbrev,
        "U1-U": skk.start_skk_conv_suffix,
    }.items():
        kt[key] = func
