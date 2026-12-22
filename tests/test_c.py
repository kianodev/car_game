# tests/test_c.py

from car_game.bin import _native_maths


def test_ping() -> None:
    assert _native_maths.ping() == 42
