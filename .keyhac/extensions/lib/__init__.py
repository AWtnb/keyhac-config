from . import clipboard, ime, mouse_cursor, sender


def setup(keymap) -> None:
    """
    Inject keymap into every lib module.
    Call this once from config.py before features / keytables are set up.
    """
    for module in (ime, sender, clipboard, mouse_cursor):
        module.setup(keymap)
