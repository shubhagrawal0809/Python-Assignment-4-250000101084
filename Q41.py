# Q41: User-defined module with a square function, imported at runtime
import importlib
import os
import shutil
import sys
import tempfile


def main():
    temp_dir = tempfile.mkdtemp(prefix="q41_")
    module_path = os.path.join(temp_dir, "q41_square_module.py")
    with open(module_path, "w", encoding="utf-8") as handle:
        handle.write("def square(number):\n    return number * number\n")
    sys.path.insert(0, temp_dir)
    try:
        module = importlib.import_module("q41_square_module")
        number = 6
        print("Square of", number, "=", module.square(number))
    finally:
        sys.path.remove(temp_dir)
        sys.modules.pop("q41_square_module", None)
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
