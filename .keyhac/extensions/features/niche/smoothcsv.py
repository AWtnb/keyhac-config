from keyhac import ThreadedAction  # ty: ignore[unresolved-import]
from lib import clipboard, sender
from lib._common import delay


def bind(keymap) -> None:
    kt = keymap.define_keytable(app="smoothcsv-app")

    direct_sender = sender.DirectSender()
    kt["S-Space"] = direct_sender("S-Space")

    def _unselect(_) -> None:
        sender.send_keys("Up", "Down")

    kt["U1-C"] = clipboard.CopyThen(_unselect)

    class LazyFilter(ThreadedAction):
        def starting(self):
            sender.send_keys("C-S-F")

        def run(self):
            delay(160)
            sender.send_keys("C-A")

    kt["LC-LS-F"] = LazyFilter()
