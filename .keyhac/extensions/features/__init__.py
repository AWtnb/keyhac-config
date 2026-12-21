from . import general, niche


def setup(keymap) -> None:
    """
    Define every key binding: global features first, then per-app keytables.
    """
    kt_global = keymap.define_keytable(focus_path_pattern="*")
    general.setup(keymap, kt_global)
    niche.setup(keymap)
