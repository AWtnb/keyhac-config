import webbrowser

from keyhac import ChooserAction, ShowClipboardTools  # ty: ignore[unresolved-import]
from lib import clipboard
from lib.text_utils.commands import CLIPBOARD_FORMAT_COMMANDS
from lib.text_utils.misc import (
    as_single_quoted_line,
    make_str_cleaner,
    simple_quote,
    to_full_letter,
    to_half_letter,
)


def bind(keymap, kt) -> None:

    clipboard.setup(keymap)

    kt["U0-V"] = clipboard.Paste()

    class ChoosePasteFormat(ChooserAction):
        def list_items(self):
            return [
                ("", "just strip", False, False),
                ("", "strip + remove whitespace", True, False),
                ("", "strip + remove linebreak", False, True),
                ("", "strip + remove whitespace and linebreak", True, True),
            ]

        def on_chosen(self, item, _):
            _icon, _label, no_space, as_single_line = item
            cleaner = make_str_cleaner(no_space, as_single_line)
            clipboard.Paste(format_func=cleaner)()

    kt["U1-V"] = ChoosePasteFormat()

    # paste with quote mark
    kt["U1-Q"] = clipboard.Paste(format_func=lambda s: "\n" + simple_quote(s) + "\n\n")
    kt["LC-U1-Q"] = clipboard.Paste(
        format_func=lambda s: "\n" + as_single_quoted_line(s) + "\n\n"
    )

    # paste as code
    def _as_code(s: str) -> str:
        code = s.strip()
        backtick = "`"
        if code.startswith(backtick) and code.endswith(backtick):
            return code
        return f"{backtick}{code}{backtick}"

    kt["U0-C-AtMark"] = clipboard.Paste(None, _as_code)

    def _as_codeblock(s: str) -> str:
        border = "```"
        if s.strip().startswith(border) and s.strip().endswith(border):
            return s

        code = s.rstrip()
        lines = list(reversed(code.splitlines()))
        while lines:
            line = lines.pop()
            if line.strip():
                lines.append(line)
                break
        return f"\n\n{border}\n{'\n'.join(reversed(lines))}\n{border}\n\n"

    kt["U0-S-AtMark"] = clipboard.Paste(None, _as_codeblock)

    # paste as fullwidth / halfwidth
    kt["U1-W"] = clipboard.Paste(format_func=lambda s: to_full_letter(s, True))
    kt["LS-U1-W"] = clipboard.Paste(format_func=lambda s: to_half_letter(s, True))

    def open_selected_url(url: str) -> None:
        try:
            webbrowser.open(url.strip())
        except Exception as e:  # noqa: BLE001
            print(e)

    kt["C-U0-O"] = clipboard.CopyThen(open_selected_url)

    CLIPBOAR_TOOL_MENU = [
        ("", name, func) for name, func in CLIPBOARD_FORMAT_COMMANDS.items()
    ]
    kt["U1-Z"] = ShowClipboardTools(CLIPBOAR_TOOL_MENU)
