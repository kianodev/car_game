# car_game/car.py

import math
import pyray as pr


class Car:
    def __init__(
        self,
        x: float = 0,
        z: float = 0,
        yaw: float = 0,
        width: float = 2,
        height: float = 1,
        length: float = 4,
        speed: float = 15,
        turn_speed: float = 2.5,
    ):
        self.x = x
        self.z = z
        self.yaw = yaw  # radians (0 = -Z)
        self.width = width
        self.height = height
        self.length = length
        self.speed = speed  # metres / sec
        self.turn_speed = turn_speed  # radians / sec

    @property
    def y(self) -> float:
        return self.height / 2

    def update(self, dt: float, throttle: float, steering: float) -> None:
        if throttle != 0.0:
            self.yaw += steering * throttle * self.turn_speed * dt
        self.x -= math.sin(self.yaw) * throttle * self.speed * dt
        self.z -= math.cos(self.yaw) * throttle * self.speed * dt

    def draw(self) -> None:
        pr.rl_push_matrix()
        pr.rl_translatef(self.x, self.y, self.z)
        pr.rl_rotatef(math.degrees(self.yaw), 0.0, 1.0, 0.0)
        pr.draw_cube(
            pr.Vector3(0.0, 0.0, 0.0), self.width, self.height, self.length, pr.RED
        )
        pr.draw_cube_wires(
            pr.Vector3(0.0, 0.0, 0.0), self.width, self.height, self.length, pr.MAROON
        )
        pr.rl_pop_matrix()
