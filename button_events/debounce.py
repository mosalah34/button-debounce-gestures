from __future__ import annotations


class Debouncer:
    """Accepts a new level only after it has been stable for `stable_ms`.

    Feed it raw samples with `update(level, now_ms)`; it returns the debounced level.
    """

    def __init__(self, stable_ms: int = 20, initial: bool = False):
        if stable_ms < 0:
            raise ValueError("stable_ms must be >= 0")
        self.stable_ms = stable_ms
        self.level = initial
        self._candidate = initial
        self._since = None

    def update(self, raw: bool, now_ms: int) -> bool:
        if raw != self._candidate:
            self._candidate = raw
            self._since = now_ms
        if self._candidate != self.level and now_ms - self._since >= self.stable_ms:
            self.level = self._candidate
        return self.level
