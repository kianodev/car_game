# main.py

from camera import Camera
from car import Car
from constants import BUILD, VERSION
from map import Map

import pyray as pr


def main() -> None:
    pr.init_window(1000, 600, f"Car Game v{VERSION} (Build {BUILD})")
    pr.set_target_fps(60)
    world_map = Map(width=100, length=100)
    car = Car(x=0, z=0)
    camera = Camera(distance=15, height=8)
    while not pr.window_should_close():
        dt = pr.get_frame_time()
        throttle = 0.0
        if pr.is_key_down(pr.KEY_W) or pr.is_key_down(pr.KEY_UP):
            throttle += 1.0
        if pr.is_key_down(pr.KEY_S) or pr.is_key_down(pr.KEY_DOWN):
            throttle -= 1.0
        steering = 0.0
        if pr.is_key_down(pr.KEY_A) or pr.is_key_down(pr.KEY_LEFT):
            steering += 1.0
        if pr.is_key_down(pr.KEY_D) or pr.is_key_down(pr.KEY_RIGHT):
            steering -= 1.0
        s_held = pr.is_key_down(pr.KEY_S)
        car.update(dt, throttle, steering)
        camera.update(dt, car, s_held)
        pr.begin_drawing()
        pr.clear_background(pr.RAYWHITE)
        pr.begin_mode_3d(camera.camera)
        world_map.draw()
        car.draw()
        pr.end_mode_3d()
        pr.end_drawing()
    pr.close_window()


if __name__ == "__main__":
    main()
