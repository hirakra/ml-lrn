import os
from pathlib import Path

PROJECT_PATH = Path("/kaggle/input/my-ml-learning-dataset/py_src")
WORKING_PATH = Path("/kaggle/working")

os.chdir(PROJECT_PATH)

import ml_lrn

os.chdir(WORKING_PATH)

from ml_lrn import main, config

config.PROJECT_ROOT = Path.cwd().resolve().parent.parent
config.DATA_DIR = config.PROJECT_ROOT / "kaggle/input/my-ml-learning-dataset/data"

if __name__ == "__main__":
    main.main()
