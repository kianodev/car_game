# src/car_game/map.py

import pyray as pr


class Map:
    def __init__(self, width: float = 100, length: float = 100) -> None:
        self.width = width
        self.length = length
        self.half_width = width / 2
        self.half_length = length / 2

    def draw(self) -> None:
        pr.draw_plane(
            pr.Vector3(0, 0, 0),
            pr.Vector2(self.width, self.length),
            pr.LIGHTGRAY,
        )
        pr.draw_grid(20, 5)
