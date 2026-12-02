from __future__ import annotations


class GestureDetector:
    """Turns a debounced level into events: 'click', 'double_click', 'long_press'.

    A single click is reported only after `double_ms` passes with no second press,
    so a double click is never reported as click + double_click.
    A long press fires once when the hold reaches `long_ms`, and no click follows its release.
    Call `update(pressed, now_ms)` regularly; it returns a list of events (usually empty).
    """

    def __init__(self, long_ms: int = 800, double_ms: int = 300):
        if long_ms <= 0 or double_ms <= 0:
            raise ValueError("long_ms and double_ms must be positive")
        self.long_ms, self.double_ms = long_ms, double_ms
        self._down = False
        self._down_at = 0
        self._long_fired = False
        self._clicks = 0
        self._last_release = 0

    def update(self, pressed: bool, now_ms: int):
        events = []
        if pressed and not self._down:
            self._down, self._down_at, self._long_fired = True, now_ms, False
        elif not pressed and self._down:
            self._down = False
            if not self._long_fired:
                self._clicks += 1
                self._last_release = now_ms
                if self._clicks == 2:
                    events.append("double_click")
                    self._clicks = 0
        if self._down and not self._long_fired and now_ms - self._down_at >= self.long_ms:
            self._long_fired = True
            self._clicks = 0
            events.append("long_press")
        if (not self._down and self._clicks == 1
                and now_ms - self._last_release >= self.double_ms):
            events.append("click")
            self._clicks = 0
        return events
