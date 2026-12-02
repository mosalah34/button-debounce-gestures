# button-debounce-gestures

Dependency-free Python for the classic problem of turning a noisy push button into clean events: debounce the signal, then detect `click`, `double_click` and `long_press`.

## Pieces

- `Debouncer(stable_ms)`: accepts a new level only after it has been steady for `stable_ms`.
- `GestureDetector(long_ms, double_ms)`: reports one event per gesture.
  - `click` is delayed by `double_ms` so a double click is never reported as click plus double click.
  - `long_press` fires once at `long_ms` while held, with no click on release.

## Example

```python
from button_events import Debouncer, GestureDetector

deb, gestures = Debouncer(20), GestureDetector(long_ms=800, double_ms=300)
while True:
    now = millis()                      # your own clock
    level = deb.update(read_pin(), now) # your own pin reader
    for event in gestures.update(level, now):
        print(event)
```

## Demo

```bash
python -m button_events
```

The demo feeds a synthetic bouncing switch (random flicker for 5 ms on each edge) through both stages: a short press, a double click, another short press and a 1.2 s hold. It prints the raw level change count and the resulting events. The bounce is simulated, not measured from a real switch.

## Tests

```bash
pip install pytest
pytest
```

Tests cover glitch rejection, single and double click timing, long press without a trailing click, and the full pipeline on bouncy input.

## Limits

- Polling based. Call `update` often (every 1 to 10 ms).
- Fixed time thresholds, no multi-button or triple-click support.
- Plain Python. To use on an ESP32, port to MicroPython or C.
- Not tested on real hardware.
