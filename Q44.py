# Q44: Import a specific function from a module
import os
import shutil
import sys
import tempfile


def main():
    temp_dir = tempfile.mkdtemp(prefix="q44_")
    with open(os.path.join(temp_dir, "q44_greet_module.py"), "w", encoding="utf-8") as handle:
        handle.write("def greet(name):\n    return 'Hello, ' + name\n")
    sys.path.insert(0, temp_dir)
    try:
        from q44_greet_module import greet
        print(greet("Divyansh"))
    finally:
        sys.path.remove(temp_dir)
        sys.modules.pop("q44_greet_module", None)
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
