# Q49: User-defined module for student marks calculation
import importlib
import os
import shutil
import sys
import tempfile

MODULE_SOURCE = """def total_marks(marks):
    return sum(marks)


def average_marks(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)
"""


def main():
    temp_dir = tempfile.mkdtemp(prefix="q49_")
    with open(os.path.join(temp_dir, "q49_marks_module.py"), "w", encoding="utf-8") as handle:
        handle.write(MODULE_SOURCE)
    sys.path.insert(0, temp_dir)
    try:
        module = importlib.import_module("q49_marks_module")
        marks = [85, 90, 78, 92, 88]
        print("Marks:", marks)
        print("Total =", module.total_marks(marks))
        print("Average =", module.average_marks(marks))
    finally:
        sys.path.remove(temp_dir)
        sys.modules.pop("q49_marks_module", None)
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
