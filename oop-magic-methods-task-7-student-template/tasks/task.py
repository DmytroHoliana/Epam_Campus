from contextlib import ContextDecorator
from datetime import datetime


class LogFile(ContextDecorator):
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.start_time = datetime.now()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = datetime.now()
        run_time = end_time - self.start_time

        if exc_val:
            error = str(exc_val)
        else:
            error = None

        line = (
            f"Start: {self.start_time} | "
            f"Run: {run_time} | "
            f"An error occurred: {error}\n"
        )

        with open(self.filename, "a") as f:
            f.write(line)

        return False
