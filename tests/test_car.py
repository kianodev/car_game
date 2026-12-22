# tests/test_car.py

from car_game.car import Car

import math


def test_car_accelerates_forward() -> None:
    car = Car()
    car.update(dt=1.0, throttle=1, steering=0)
    assert car.velocity == car.acceleration
    assert car.z < 0  # yaw=0 faces -Z


def test_car_clamps_to_max_speed() -> None:
    car = Car(max_speed=10, acceleration=20)
    car.update(dt=1.0, throttle=1, steering=0)
    assert car.velocity == 10


def test_car_brakes_and_locks_before_reversing() -> None:
    car = Car(acceleration=10)
    car.velocity = 5
    car.update(dt=1.0, throttle=-1, steering=0)
    assert car.velocity == 0
    assert car.brake_locked is True


def test_car_steers_when_moving() -> None:
    car = Car(turn_speed=2.0)
    car.velocity = 5
    car.update(dt=0.5, throttle=0, steering=1)
    assert math.isclose(car.yaw, 1.0)
