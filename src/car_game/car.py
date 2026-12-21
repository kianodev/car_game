# src/car_game/car.py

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
        max_speed: float = 50,
        max_reverse_speed: float = 10,
        acceleration: float = 10,
        drag: float = 2.5,
        turn_speed: float = 2.5,
    ) -> None:
        self.x = x
        self.z = z
        self.yaw = yaw  # radians (0 = -Z)
        self.width = width
        self.height = height
        self.length = length
        self.velocity = 0  # metres / sec
        self.max_speed = max_speed  # metres / sec
        self.max_reverse_speed = max_reverse_speed  # metres / sec
        self.acceleration = acceleration  # metres / sec squared
        self.drag = drag  # metres / sec squared
        self.turn_speed = turn_speed  # radians / sec
        self.brake_locked = False

    @property
    def y(self) -> float:
        return self.height / 2

    def update(self, dt: float, throttle: float, steering: float) -> None:
        if throttle == 0:
            self.brake_locked = False
            if self.velocity > 0:
                self.velocity = max(0, self.velocity - self.drag * dt)
            elif self.velocity < 0:
                self.velocity = min(0, self.velocity + self.drag * dt)
        elif throttle > 0:
            if self.velocity < 0:
                self.velocity = min(0, self.velocity + self.acceleration * dt)
                if self.velocity == 0:
                    self.brake_locked = True
            elif not self.brake_locked:
                self.velocity = min(
                    self.max_speed, self.velocity + self.acceleration * dt
                )
        elif throttle < 0:
            if self.velocity > 0:
                self.velocity = max(0, self.velocity - self.acceleration * dt)
                if self.velocity == 0:
                    self.brake_locked = True
            elif not self.brake_locked:
                self.velocity = max(
                    -self.max_reverse_speed, self.velocity - self.acceleration * dt
                )
        if self.velocity != 0:
            direction = 1 if self.velocity > 0 else -1
            self.yaw += steering * direction * self.turn_speed * dt
        self.x -= math.sin(self.yaw) * self.velocity * dt
        self.z -= math.cos(self.yaw) * self.velocity * dt

    def draw(self) -> None:
        pr.rl_push_matrix()
        pr.rl_translatef(self.x, self.y, self.z)
        pr.rl_rotatef(math.degrees(self.yaw), 0, 1, 0)
        pr.draw_cube(pr.Vector3(0, 0, 0), self.width, self.height, self.length, pr.RED)
        pr.draw_cube_wires(
            pr.Vector3(0, 0, 0), self.width, self.height, self.length, pr.MAROON
        )
        pr.rl_pop_matrix()
