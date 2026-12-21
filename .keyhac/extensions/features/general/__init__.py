from . import (
    app_switcher,
    core,
    cursor_motion,
    ime,
    pasting,
    sending,
    tiling,
    web_search,
)


def setup(keymap, kt) -> None:
    for module in [
        app_switcher,
        core,
        cursor_motion,
        ime,
        pasting,
        sending,
        tiling,
        web_search,
    ]:
        module.bind(keymap, kt)
