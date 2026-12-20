# camera.py

from car import Car
import pyray as pr


class Camera:
    def __init__(
        self,
        distance: float = 15,
        height: float = 8,
        fovy: float = 45,
    ) -> None:
        self.distance = distance
        self.height = height
        self.camera = pr.Camera3D()
        self.camera.up = pr.Vector3(0, 1, 0)
        self.camera.fovy = fovy
        self.camera.projection = pr.CAMERA_PERSPECTIVE

    def update(self, car: Car) -> None:
        self.camera.target = pr.Vector3(car.x, car.y, car.z)
        self.camera.position = pr.Vector3(
            car.x, car.y + self.height, car.z + self.distance
        )
