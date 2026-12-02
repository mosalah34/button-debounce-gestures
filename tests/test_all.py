import pytest
from button_events import Debouncer, GestureDetector
from button_events.demo import run


def test_debouncer_ignores_short_glitch_accepts_stable():
    d = Debouncer(20)
    assert d.update(True, 0) is False
    assert d.update(False, 5) is False
    assert d.update(True, 10) is False
    assert d.update(True, 29) is False
    assert d.update(True, 30) is True


def test_bad_params():
    with pytest.raises(ValueError):
        Debouncer(-1)
    with pytest.raises(ValueError):
        GestureDetector(long_ms=0)


def drive(gd, steps):
    ev = []
    for t, p in steps:
        ev += [(t, e) for e in gd.update(p, t)]
    return ev


def test_single_click_after_double_window():
    gd = GestureDetector(long_ms=800, double_ms=300)
    ev = drive(gd, [(0, False), (100, True), (180, False), (479, False), (480, False)])
    assert [e for _, e in ev] == ["click"] and ev[0][0] == 480


def test_double_click_not_preceded_by_click():
    gd = GestureDetector()
    ev = drive(gd, [(100, True), (180, False), (250, True), (330, False), (900, False)])
    assert [e for _, e in ev] == ["double_click"]


def test_long_press_fires_once_without_click():
    gd = GestureDetector(long_ms=800)
    steps = [(t, True) for t in range(0, 1500, 10)] + [(1500, False), (2500, False)]
    assert [e for _, e in drive(gd, steps)] == ["long_press"]


def test_pipeline_with_bounce_yields_clean_events():
    events, edges = run([(100, 80), (300, 80), (1500, 80), (2500, 1200)])
    assert edges > 8  # raw signal really is bouncy
    assert [e for _, e in events] == ["double_click", "click", "long_press"]
