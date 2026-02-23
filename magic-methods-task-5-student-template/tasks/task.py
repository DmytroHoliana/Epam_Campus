import os
import uuid
from shutil import rmtree


class TempDir:
    def __enter__(self):
        self.old_dir = os.getcwd()
        self.new_dir = os.path.join(self.old_dir, str(uuid.uuid4()))
        os.mkdir(self.new_dir)
        os.chdir(self.new_dir)
        return self.new_dir

    def __exit__(self, exc_type, exc_val, exc_tb):
        os.chdir(self.old_dir)
        rmtree(self.new_dir)
