import random

from . import Debouncer, GestureDetector, bouncy_press


def run(presses, tail_ms=600, seed=1):
    """presses: list of (start_ms, hold_ms). Returns [(time_ms, event)] and the raw edge count."""
    rng = random.Random(seed)
    samples = {}
    for s, h in presses:
        for t, lvl in bouncy_press(s, h, rng=rng):
            samples[t] = lvl
    last = max(samples) + tail_ms
    deb, gd = Debouncer(20), GestureDetector()
    events, raw_edges, prev, raw = [], 0, False, False
    for t in range(0, last):
        raw = samples.get(t, raw if t in samples else False)
        raw_edges += raw != prev
        prev = raw
        for e in gd.update(deb.update(raw, t), t):
            events.append((t, e))
    return events, raw_edges


def main():
    print("Synthetic bouncing switch, not a real one.")
    events, edges = run([(100, 80), (300, 80), (1500, 80), (2500, 1200)])
    print(f"raw level changes: {edges}")
    for t, e in events:
        print(f"{t:>5} ms  {e}")


if __name__ == "__main__":
    main()
