# src/car_game/camera.py

from car_game.car import Car

import math
import pyray as pr


def wrap_angle(angle: float) -> float:
    return (angle + math.pi) % (2 * math.pi) - math.pi


class Camera:
    def __init__(
        self,
        distance: float = 15,
        height: float = 8,
        fovy: float = 45,
        reverse_delay: float = 0.25,
        flip_speed: float = 6,
        min_distance: float = 5,
        max_distance: float = 50,
        zoom_speed: float = 20,
        orbit_speed: float = 2,
        orbit_return_delay: float = 0.25,
        orbit_return_speed: float = 4,
    ) -> None:
        self.distance = distance
        self.height = height
        self.reverse_delay = reverse_delay
        self.flip_speed = flip_speed  # radians / sec
        self.min_distance = min_distance
        self.max_distance = max_distance
        self.zoom_speed = zoom_speed
        self.orbit_speed = orbit_speed
        self.orbit_return_delay = orbit_return_delay
        self.orbit_return_speed = orbit_return_speed
        self.reverse_timer = 0
        self.reverse_yaw_offset = 0
        self.manual_yaw_offset = 0
        self.orbit_return_timer = 0
        self.camera = pr.Camera3D()
        self.camera.up = pr.Vector3(0, 1, 0)
        self.camera.fovy = fovy
        self.camera.projection = pr.CAMERA_PERSPECTIVE

    def update(
        self,
        dt: float,
        car: Car,
        is_reversing: bool,
        zoom: float = 0,
        orbit: float = 0,
        is_driving: bool = False,
    ) -> None:
        self.distance -= zoom * self.zoom_speed * dt
        self.distance = max(self.min_distance, min(self.max_distance, self.distance))
        if orbit != 0:
            self.orbit_return_timer = 0
            self.manual_yaw_offset = wrap_angle(
                self.manual_yaw_offset + orbit * self.orbit_speed * dt
            )
        elif is_driving and self.manual_yaw_offset != 0:
            self.orbit_return_timer += dt
            if self.orbit_return_timer >= self.orbit_return_delay:
                step = self.orbit_return_speed * dt
                if self.manual_yaw_offset > 0:
                    self.manual_yaw_offset = max(0, self.manual_yaw_offset - step)
                else:
                    self.manual_yaw_offset = min(0, self.manual_yaw_offset + step)
        else:
            self.orbit_return_timer = 0
        if is_reversing:
            self.reverse_timer += dt
        else:
            self.reverse_timer = 0
        if self.reverse_timer >= self.reverse_delay:
            target_offset = math.pi
        else:
            target_offset = 0
        step = self.flip_speed * dt
        if self.reverse_yaw_offset < target_offset:
            self.reverse_yaw_offset = min(self.reverse_yaw_offset + step, target_offset)
        elif self.reverse_yaw_offset > target_offset:
            self.reverse_yaw_offset = max(self.reverse_yaw_offset - step, target_offset)
        total_yaw = car.yaw + self.reverse_yaw_offset + self.manual_yaw_offset
        offset_x = math.sin(total_yaw) * self.distance
        offset_z = math.cos(total_yaw) * self.distance
        self.camera.target = pr.Vector3(car.x, car.y, car.z)
        self.camera.position = pr.Vector3(
            car.x + offset_x,
            car.y + self.height,
            car.z + offset_z,
        )
