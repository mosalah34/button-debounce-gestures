"""Synthetic switch bounce. Made up for tests and the demo, not measured from a real switch."""
from __future__ import annotations

import random


def bouncy_press(start_ms, hold_ms, bounce_ms=5, rng=None):
    """Return (time_ms, level) samples every 1 ms for one press, with bounce on both edges."""
    rng = rng or random.Random(0)
    end = start_ms + hold_ms
    out = []
    for t in range(start_ms - 5, end + 40):
        if start_ms <= t < start_ms + bounce_ms or end <= t < end + bounce_ms:
            level = rng.random() < 0.5
        else:
            level = start_ms + bounce_ms <= t < end
        out.append((t, level))
    return out
