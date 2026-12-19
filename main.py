# car_game/main.py

from car import Car
from constants import VERSION
from map import Map

import pyray as pr


def main() -> None:
    pr.init_window(1000, 600, f"Car Game v{VERSION}")
    pr.set_target_fps(60)
    world_map = Map(width=100, length=100)
    car = Car(x=0, z=0)
    # NOTE: Static camera will be removed once (functional) car in place
    camera = pr.Camera3D()
    camera.position = pr.Vector3(0, 70, 100)
    camera.target = pr.Vector3(0, 0, 0)
    camera.up = pr.Vector3(0, 1, 0)
    camera.fovy = 45
    camera.projection = pr.CAMERA_PERSPECTIVE
    while not pr.window_should_close():
        pr.begin_drawing()
        pr.clear_background(pr.RAYWHITE)
        pr.begin_mode_3d(camera)
        world_map.draw()
        car.draw()
        pr.end_mode_3d()
        pr.end_drawing()
    pr.close_window()


if __name__ == "__main__":
    main()
