# plugin.py

# NOTE: Car Game alternative entrypoint for the Flyshell CLI

from flyshell import BasePlugin

from car_game.constants import VERSION
from car_game.main import main

from contextlib import redirect_stderr, redirect_stdout
import pyray as pr


class CarGamePlugin(BasePlugin):
    name = "Car Game"
    description = "A prototype racing simulator."
    version = VERSION
    author = "Kianodev"
    identifier = "car-game"
    third_pty_libs = ["pyray"]

    def execute(self, args: list) -> None:
        pr.set_trace_log_level(pr.LOG_NONE)
        try:
            with redirect_stdout(self.stdout), redirect_stderr(self.stderr):
                main()
        finally:
            pr.set_trace_log_level(pr.LOG_INFO)
