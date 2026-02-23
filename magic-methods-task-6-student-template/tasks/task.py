import os


class Cd:
    def __init__(self, path):
        if not os.path.isdir(path):
            raise ValueError("Directory does not exist or is not a directory")
        self.path = path

    def __enter__(self):
        self.old_dir = os.getcwd()
        os.chdir(self.path)

    def __exit__(self, exc_type, exc_val, exc_tb):
        os.chdir(self.old_dir)
