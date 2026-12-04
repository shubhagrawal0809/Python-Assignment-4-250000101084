# Q46: Import a module using an alias
import importlib
import os
import shutil
import sys
import tempfile


def main():
    temp_dir = tempfile.mkdtemp(prefix="q46_")
    with open(os.path.join(temp_dir, "q46_text_module.py"), "w", encoding="utf-8") as handle:
        handle.write("def upper(text):\n    return text.upper()\n")
    sys.path.insert(0, temp_dir)
    try:
        tm = importlib.import_module("q46_text_module")
        print(tm.upper("python programming"))
    finally:
        sys.path.remove(temp_dir)
        sys.modules.pop("q46_text_module", None)
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
