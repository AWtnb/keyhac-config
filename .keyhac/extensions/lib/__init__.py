from . import clipboard, mouse_cursor, sender, skk


def setup(keymap) -> None:
    """
    Inject keymap into every lib module.
    Call this once from config.py before features / keytables are set up.
    """
    for module in (clipboard, mouse_cursor, sender, skk):
        module.setup(keymap)
