# tests/test_camera.py

from car_game.camera import Camera, wrap_angle
from car_game.car import Car

import math


def test_wrap_angle() -> None:
    assert math.isclose(wrap_angle(0), 0)
    assert math.isclose(wrap_angle(3 * math.pi), -math.pi)
    assert math.isclose(wrap_angle(-3 * math.pi), -math.pi)


def test_camera_zoom_clamps() -> None:
    car = Car()
    cam = Camera(distance=15, min_distance=5, max_distance=20, zoom_speed=20)
    cam.update(dt=1.0, car=car, is_reversing=False, zoom=1)
    assert cam.distance == 5
    cam.update(dt=2.0, car=car, is_reversing=False, zoom=-1)
    assert cam.distance == 20


def test_camera_orbit_return_timer_initialized() -> None:
    car = Car()
    cam = Camera()
    cam.manual_yaw_offset = 0.5
    cam.update(dt=0.1, car=car, is_reversing=False, is_driving=True)
    assert cam.orbit_return_timer > 0


def test_camera_reverse_flip_after_delay() -> None:
    car = Car()
    cam = Camera(reverse_delay=0.25, flip_speed=10)
    cam.update(dt=0.3, car=car, is_reversing=True)
    assert cam.reverse_yaw_offset > 0
