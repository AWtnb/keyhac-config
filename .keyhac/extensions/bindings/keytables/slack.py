from lib import ime, sender


def bind(keymap) -> None:
    kt = keymap.define_keytable(app="slack.exe", class_name="Chrome_WidgetWin_1")

    kt["C-K"] = sender.SendThen(ime.disable_ime, ["C-K"], 60)
    kt["F3"] = kt["C-K"]
    kt["C-E"] = kt["C-K"]
    direct_sender = sender.DirectSender()
    kt["F1"] = direct_sender("S-SemiColon", "Colon")
    kt["C-O"] = direct_sender("C-O")
