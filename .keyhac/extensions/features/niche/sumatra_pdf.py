from lib import sender


def bind(keymap) -> None:
    kt = keymap.define_keytable(
        custom_condition_func=(
            lambda focus: focus.app_name == "SumatraPDF" and focus.class_name != "Edit"
        )
    )

    direct_sender = sender.DirectSender()
    for key in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        kt[key] = direct_sender(key)
