import features  # ty: ignore[import-not-found]
import lib  # ty: ignore[import-not-found]
from keyrate import set_keyrate  # ty: ignore[import-not-found]


def configure(keymap) -> None:
    """
    https://github.com/crftwr/keyhac/blob/main/keyhac/_config.py
    """

    # user modifier
    keymap.replace_key("(29)", 235)  # "muhenkan" => 235
    keymap.replace_key("(28)", 236)  # "henkan" => 236
    keymap.define_modifier(235, "User0")  # "muhenkan" => "U0"
    keymap.define_modifier(236, "User1")  # "henkan" => "U1"

    # clipboard history
    keymap.clipboard_history.max_items = 500
    keymap.clipboard_history.max_data_size = 10 * 1024 * 1024

    lib.setup(keymap)
    features.setup(keymap)

    # keyrate
    if keymap.platform == "windows":
        set_keyrate(delay_ms=180, repeat_ms=14)
