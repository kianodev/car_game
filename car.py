# car_game/car.py

import pyray as pr


class Car:
    def __init__(
        self,
        x: float = 0,
        z: float = 0,
        width: float = 2,
        height: float = 1,
        length: float = 4,
        speed: float = 15,
    ):
        self.x = x
        self.z = z
        self.width = width
        self.height = height
        self.length = length
        self.speed = speed

    @property
    def y(self) -> float:
        return self.height / 2

    def update(self, dt: float, move_forward: bool) -> None:
        if move_forward:
            self.z -= self.speed * dt

    def draw(self) -> None:
        pos = pr.Vector3(self.x, self.y, self.z)
        pr.draw_cube(pos, self.width, self.height, self.length, pr.RED)
        pr.draw_cube_wires(pos, self.width, self.height, self.length, pr.MAROON)
