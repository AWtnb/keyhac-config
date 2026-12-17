from collections.abc import Callable

from keyhac import ThreadedAction  # ty: ignore[unresolved-import]

from . import ime as ime_tool
from ._common import CallbackFunc, delay


def setup(_keymap) -> None:
    global keymap  # ty: ignore[unresolved-global]
    keymap = _keymap


def send_keys(*keys: str) -> None:
    with keymap.get_input_context() as ctx:
        for key in keys:
            ctx.send_key(key)


def _send_sequence(inter_stroke_pause: int, *sequence: str) -> None:
    with keymap.get_input_context() as ctx:
        for key in sequence:
            delay(inter_stroke_pause)
            try:
                ctx.send_key(key)
            except (ValueError, KeyError):
                ctx.send_text(key)


# class Sender:
#     def __init__(self, inter_stroke_pause: int = 0, *sequence: str) -> None:
#         self._inter_stroke_pause = inter_stroke_pause
#         self._sequence = sequence

#     def __call__(self) -> None:
#         origin = ime_tool.get_status()
#         ime_tool.disable_ime()
#         _send_sequence(self._inter_stroke_pause, *self._sequence)
#         if origin:
#             ime_tool.to_skk_kana()


class SKKSender:
    def __init__(self, inter_stroke_pause: int = 0) -> None:
        self._inter_stroke_pause = inter_stroke_pause

    def _set_mode(self) -> bool:
        raise NotImplementedError

    def __call__(self, *sequence: str) -> CallbackFunc:

        def _sender() -> None:
            if self._set_mode():
                _send_sequence(self._inter_stroke_pause, *sequence)
                self._post_process()

        return _sender

    def _post_process(self) -> None:
        return


class KanaSender(SKKSender):
    def _set_mode(self) -> bool:
        return ime_tool.to_skk_kana()


class LatinSender(SKKSender):
    def _set_mode(self) -> bool:
        return ime_tool.to_skk_latin()


class ConvSender(SKKSender):
    def _set_mode(self) -> bool:
        return ime_tool.start_skk_conv()


class DirectSender(SKKSender):
    def _set_mode(self) -> bool:
        return ime_tool.disable_ime()


class SendThen(ThreadedAction):
    def __init__(
        self,
        deferred: Callable,
        sequence: list[str],
        inter_stroke_pause: int = 0,
    ):
        self.inter_stroke_pause = inter_stroke_pause
        self.sequence = sequence
        self.deferred = deferred

    def run(self) -> None:
        _send_sequence(self.inter_stroke_pause, *self.sequence)

    def finished(self, _) -> None:
        self.deferred()
