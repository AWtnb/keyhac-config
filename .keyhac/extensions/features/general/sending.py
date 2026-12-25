from lib import sender, skk


def bind(_keymap, kt) -> None:

    kana_sender = sender.KanaSender()
    conv_sender = sender.ConvSender()
    direct_sender = sender.DirectSender()

    kt["U1-U"] = conv_sender(skk.AFFIX_KEY)

    kt["U0-P"] = kana_sender("・")

    kt["Yen"] = sender.SendThen(skk.disable_ime, ["Yen"])
    kt["U0-AtMark"] = sender.SendThen(
        skk.disable_ime, ["LS-AtMark", "LS-AtMark", "Left"]
    )
    kt["U0-5"] = sender.SendThen(
        skk.disable_ime, ["S-7", "S-5", "S-5", "S-7", "Left", "Left"]
    )

    # select-to-left with ime control
    kt["U1-B"] = sender.SendThen(skk.enable_ime, ["S-Left"])
    kt["U1-Space"] = sender.SendThen(skk.enable_ime, ["C-S-Left"])

    for key, symbol in {
        "S-U0-Colon": "\uff1a",  # FULLWIDTH COLON
        "S-U0-Comma": "\uff0c",  # FULLWIDTH COMMA
        "S-U0-Period": "\uff0e",  # FULLWIDTH PERIOD
    }.items():
        kt[key] = kana_sender(symbol)

    for key, pair in {
        "U0-8": ["\u300e", "\u300f"],  # WHITE CORNER BRACKET 『』
        "U0-9": ["\u3010", "\u3011"],  # BLACK LENTICULAR BRACKET 【】
        "U0-OpenBracket": ["\u300c", "\u300d"],  # CORNER BRACKET 「」
        "U1-2": ["\u201c", "\u201d"],  # DOUBLE QUOTATION MARK “”
        "U1-7": ["\u2018", "\u2019"],  # SINGLE QUOTATION MARK ‘’
        "U1-8": ["\uff08", "\uff09"],  # FULLWIDTH PARENTHESIS （）
        "U0-Y": ["\u3008", "\u3009"],  # ANGLE BRACKET 〈〉
        "U1-Y": ["\u300a", "\u300b"],  # DOUBLE ANGLE BRACKET 《》
        "U1-T": ["\u3014", "\u3015"],  # TORTOISE BRACKET 〔〕
        "U1-OpenBracket": ["\uff3b", "\uff3d"],  # FULLWIDTH SQUARE BRACKET ［］
    }.items():
        kt[key] = kana_sender(*pair, "Left")

    for key, sent in {
        "Decimal": ["Period"],
        "U0-Colon": ["Colon"],
        "U0-Slash": ["Slash"],
        "U1-Minus": ["Minus"],
        "C-U0-U": ["Minus"],
        "U0-Comma": ["Comma"],
        "U0-Period": ["Period"],
        "S-U0-Enter": ["U-Shift", "Period"],
        "S-U0-7": ["1.", "Space"],
        "S-U0-8": ["Minus", "Space"],
        "U0-T": ["</>", "Left", "S-Left"],
        "U0-1": ["S-1"],
    }.items():
        kt[key] = direct_sender(*sent)

    for key, circumfix in {
        "U0-CloseBracket": ["[", "]"],
        "U1-9": ["(", ")"],
        "U1-CloseBracket": ["{", "}"],
    }.items():
        _, suffix = circumfix
        sequence = circumfix + ["Left"] * len(suffix)
        kt[key] = direct_sender(*sequence)
