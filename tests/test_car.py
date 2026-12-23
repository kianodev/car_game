# tests/test_car.py

from car_game.car import Car

import math


def test_car_accelerates_forward() -> None:
    car = Car()
    car.update(dt=1.0, throttle=1, steering=0)
    assert math.isclose(car.velocity, car.acceleration)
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
    car = Car(
        turn_speed=2.0,
        min_turn_speed_threshold=0.0,
        high_speed_turn_falloff=0.0,
    )
    car.velocity = 5
    car.update(dt=0.5, throttle=0, steering=1)
    assert math.isclose(car.yaw, 1.0)


def test_car_does_not_steer_at_standstill() -> None:
    car = Car()
    car.update(dt=0.5, throttle=0, steering=1)
    assert car.yaw == 0


def test_car_steering_scales_with_speed() -> None:
    slow = Car(drag=0.0)
    slow.velocity = 1.0
    slow.update(dt=0.25, throttle=0, steering=1)

    mid = Car(drag=0.0)
    mid.velocity = 6.0
    mid.update(dt=0.25, throttle=0, steering=1)

    fast = Car(drag=0.0)
    fast.velocity = 50.0
    fast.update(dt=0.25, throttle=0, steering=1)

    assert slow.yaw < mid.yaw
    assert fast.yaw < mid.yaw


def test_car_reversing_steers_opposite_direction() -> None:
    forward = Car(drag=0.0)
    forward.velocity = 10.0
    forward.update(dt=0.25, throttle=0, steering=1)

    reverse = Car(drag=0.0)
    reverse.velocity = -10.0
    reverse.update(dt=0.25, throttle=0, steering=1)

    assert math.isclose(forward.yaw, -reverse.yaw)


def test_car_substepping_is_consistent() -> None:
    single = Car()
    single.update(dt=1.0, throttle=1, steering=1)

    chunked = Car()
    for _ in range(60):
        chunked.update(dt=1.0 / 60.0, throttle=1, steering=1)

    assert math.isclose(single.velocity, chunked.velocity, rel_tol=1e-6)
    assert math.isclose(single.yaw, chunked.yaw, rel_tol=1e-4)
    assert math.isclose(single.x, chunked.x, rel_tol=1e-4)
    assert math.isclose(single.z, chunked.z, rel_tol=1e-4)
