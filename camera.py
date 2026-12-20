# camera.py

from car import Car

import math
import pyray as pr


class Camera:
    def __init__(
        self,
        distance: float = 15,
        height: float = 8,
        fovy: float = 45,
        reverse_delay: float = 0.25,
        flip_speed: float = 6,
    ) -> None:
        self.distance = distance
        self.height = height
        self.reverse_delay = reverse_delay
        self.flip_speed = flip_speed  # radians / sec
        self.reverse_timer = 0.0
        self.reverse_yaw_offset = 0.0
        self.camera = pr.Camera3D()
        self.camera.up = pr.Vector3(0, 1, 0)
        self.camera.fovy = fovy
        self.camera.projection = pr.CAMERA_PERSPECTIVE

    def update(self, dt: float, car: Car, is_reversing: bool) -> None:
        if is_reversing:
            self.reverse_timer += dt
        else:
            self.reverse_timer = 0.0
        if self.reverse_timer >= self.reverse_delay:
            target_offset = math.pi
        else:
            target_offset = 0.0
        step = self.flip_speed * dt
        if self.reverse_yaw_offset < target_offset:
            self.reverse_yaw_offset = min(self.reverse_yaw_offset + step, target_offset)
        elif self.reverse_yaw_offset > target_offset:
            self.reverse_yaw_offset = max(self.reverse_yaw_offset - step, target_offset)
        total_yaw = car.yaw + self.reverse_yaw_offset
        offset_x = math.sin(total_yaw) * self.distance
        offset_z = math.cos(total_yaw) * self.distance
        self.camera.target = pr.Vector3(car.x, car.y, car.z)
        self.camera.position = pr.Vector3(
            car.x + offset_x,
            car.y + self.height,
            car.z + offset_z,
        )
