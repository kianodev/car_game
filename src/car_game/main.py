# src/car_game/main.py

from car_game.camera import Camera
from car_game.car import Car
from car_game.constants import BUILD, VERSION
from car_game.map import Map

import pyray as pr


def main() -> None:
    pr.init_window(1000, 600, f"Car Game v{VERSION} (Build {BUILD})")
    pr.set_target_fps(60)
    world_map = Map(width=100, length=100)
    car = Car(x=0, z=0)
    camera = Camera(distance=15, height=8)
    while not pr.window_should_close():
        dt = pr.get_frame_time()
        throttle = 0
        if pr.is_key_down(pr.KEY_W):
            throttle += 1
        if pr.is_key_down(pr.KEY_S):
            throttle -= 1
        steering = 0
        if pr.is_key_down(pr.KEY_A):
            steering += 1
        if pr.is_key_down(pr.KEY_D):
            steering -= 1
        zoom = 0
        if pr.is_key_down(pr.KEY_UP):
            zoom += 1
        if pr.is_key_down(pr.KEY_DOWN):
            zoom -= 1
        orbit = 0
        if pr.is_key_down(pr.KEY_LEFT):
            orbit += 1
        if pr.is_key_down(pr.KEY_RIGHT):
            orbit -= 1
        is_reversing = throttle < 0 and car.velocity < 0
        is_driving = throttle != 0
        car.update(dt, throttle, steering)
        camera.update(dt, car, is_reversing, zoom, orbit, is_driving)
        pr.begin_drawing()
        pr.clear_background(pr.RAYWHITE)
        pr.begin_mode_3d(camera.camera)
        world_map.draw()
        car.draw()
        pr.end_mode_3d()
        pr.draw_text(f"Speed: {car.velocity:.1f} m/s", 10, 10, 20, pr.DARKGRAY)
        pr.end_drawing()
    pr.close_window()


if __name__ == "__main__":
    main()
