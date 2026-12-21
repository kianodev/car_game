# Car Game

Car Game is an in-development racing game prototype made in Python.

## System Requirements & Installation

Car Game requires `raylib` and Python 3.11+, install as shown below:
```bash
pip install raylib
git clone https://github.com/kianodev/car_game
cd car_game
pip install -e .
```

Car Game is runnable both as a standalone package and as a plugin with the [Flyshell CLI](https://pypi.org/project/flyshell). Flyshell doesn't currently have a native package manager but you can drop the entire project into `Flyshell/plugins` within your app directory and the game will be callable as `car-game` within Flyshell itself.