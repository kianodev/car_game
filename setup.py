# setup.py

from setuptools import Extension, setup

native_maths = Extension(
    name="car_game.bin._native_maths",
    sources=[
        "c_src/maths/maths.c",
        "c_src/maths/car/car.c",
        "c_src/maths/car/steering.c",
        "c_src/maths/camera/camera.c",
    ],
    include_dirs=["c_src/maths"],
)

setup(
    ext_modules=[native_maths],
)
