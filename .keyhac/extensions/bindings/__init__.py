from . import features, keytables


def setup(keymap) -> None:
    """
    Define every key binding: global features first, then per-app keytables.
    """
    kt_global = keymap.define_keytable(focus_path_pattern="*")
    features.setup(keymap, kt_global)
    keytables.setup(keymap)
