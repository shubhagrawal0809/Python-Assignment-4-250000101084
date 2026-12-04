# Q45: Demonstrate "from module import *"
import atexit
import os
import shutil
import sys
import tempfile

_temp_dir = tempfile.mkdtemp(prefix="q45_")
atexit.register(lambda: shutil.rmtree(_temp_dir, ignore_errors=True))
with open(os.path.join(_temp_dir, "q45_math_module.py"), "w", encoding="utf-8") as _handle:
    _handle.write(
        "def add(a, b):\n"
        "    return a + b\n\n"
        "def multiply(a, b):\n"
        "    return a * b\n"
    )
if _temp_dir not in sys.path:
    sys.path.insert(0, _temp_dir)

from q45_math_module import *


def main():
    print("Add =", add(3, 4))
    print("Multiply =", multiply(3, 4))


if __name__ == "__main__":
    main()
