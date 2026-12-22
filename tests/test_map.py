# tests/test_map.py

from car_game.map import Map


def test_map_dimensions() -> None:
    m = Map(width=100, length=60)
    assert m.half_width == 50
    assert m.half_length == 30
