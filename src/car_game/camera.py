# src/car_game/camera.py

from car_game.bin import _native_maths
from car_game.car import Car

import pyray as pr


def wrap_angle(angle: float) -> float:
    return _native_maths.wrap_angle(angle)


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
        (
            self.distance,
            self.reverse_timer,
            self.reverse_yaw_offset,
            self.manual_yaw_offset,
            self.orbit_return_timer,
            target_x,
            target_y,
            target_z,
            pos_x,
            pos_y,
            pos_z,
        ) = _native_maths.camera_update(
            self.distance,
            self.reverse_timer,
            self.reverse_yaw_offset,
            self.manual_yaw_offset,
            self.orbit_return_timer,
            self.height,
            self.reverse_delay,
            self.flip_speed,
            self.min_distance,
            self.max_distance,
            self.zoom_speed,
            self.orbit_speed,
            self.orbit_return_delay,
            self.orbit_return_speed,
            dt,
            car.x,
            car.y,
            car.z,
            car.yaw,
            is_reversing,
            zoom,
            orbit,
            is_driving,
        )
        self.camera.target = pr.Vector3(target_x, target_y, target_z)
        self.camera.position = pr.Vector3(pos_x, pos_y, pos_z)
