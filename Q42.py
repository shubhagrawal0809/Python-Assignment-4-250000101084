# Q42: Module with add, subtract, multiply and divide functions
import importlib
import os
import shutil
import sys
import tempfile

MODULE_SOURCE = """def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b
"""


def main():
    temp_dir = tempfile.mkdtemp(prefix="q42_")
    with open(os.path.join(temp_dir, "q42_calc_module.py"), "w", encoding="utf-8") as handle:
        handle.write(MODULE_SOURCE)
    sys.path.insert(0, temp_dir)
    try:
        module = importlib.import_module("q42_calc_module")
        a, b = 12, 4
        print("Add =", module.add(a, b))
        print("Subtract =", module.subtract(a, b))
        print("Multiply =", module.multiply(a, b))
        print("Divide =", module.divide(a, b))
    finally:
        sys.path.remove(temp_dir)
        sys.modules.pop("q42_calc_module", None)
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
