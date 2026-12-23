# tests/test_c.py

from car_game.bin import _native_maths

import math


def test_ping() -> None:
    assert _native_maths.ping() == 42


def test_wrap_angle() -> None:
    assert math.isclose(_native_maths.wrap_angle(0.0), 0.0)
    assert math.isclose(_native_maths.wrap_angle(3.0 * math.pi), -math.pi)
    assert math.isclose(_native_maths.wrap_angle(-3.0 * math.pi), -math.pi)


def test_turn_speed_zero_at_standstill() -> None:
    assert _native_maths.compute_turn_speed(0.0, 2.5, 6.0, 0.04) == 0.0


def test_turn_speed_low_speed_ramp() -> None:
    low = _native_maths.compute_turn_speed(2.0, 2.5, 6.0, 0.04)
    mid = _native_maths.compute_turn_speed(6.0, 2.5, 6.0, 0.04)
    assert 0.0 < low < mid


def test_turn_speed_high_speed_falloff() -> None:
    mid = _native_maths.compute_turn_speed(6.0, 2.5, 6.0, 0.04)
    fast = _native_maths.compute_turn_speed(50.0, 2.5, 6.0, 0.04)
    assert 0.0 < fast < mid


def test_turn_speed_reverse_symmetry() -> None:
    forward = _native_maths.compute_turn_speed(15.0, 2.5, 6.0, 0.04)
    reverse = _native_maths.compute_turn_speed(-15.0, 2.5, 6.0, 0.04)
    assert math.isclose(forward, reverse)


def test_turn_speed_flat_when_disabled() -> None:
    assert math.isclose(_native_maths.compute_turn_speed(10.0, 2.5, 0.0, 0.0), 2.5)
    assert math.isclose(_native_maths.compute_turn_speed(50.0, 2.5, 0.0, 0.0), 2.5)
