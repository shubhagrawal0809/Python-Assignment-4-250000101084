# Q50: User-defined package with two modules
import os
import shutil
import sys
import tempfile


def main():
    package_root = tempfile.mkdtemp(prefix="q50_")
    package_dir = os.path.join(package_root, "q50_package")
    os.makedirs(package_dir)
    with open(os.path.join(package_dir, "__init__.py"), "w", encoding="utf-8") as handle:
        handle.write("")
    with open(os.path.join(package_dir, "arithmetic.py"), "w", encoding="utf-8") as handle:
        handle.write("def add(a, b):\n    return a + b\n")
    with open(os.path.join(package_dir, "geometry.py"), "w", encoding="utf-8") as handle:
        handle.write("def square_area(side):\n    return side * side\n")
    sys.path.insert(0, package_root)
    try:
        from q50_package import arithmetic, geometry
        print("add(5, 3) =", arithmetic.add(5, 3))
        print("square_area(4) =", geometry.square_area(4))
    finally:
        sys.path.remove(package_root)
        sys.modules.pop("q50_package", None)
        sys.modules.pop("q50_package.arithmetic", None)
        sys.modules.pop("q50_package.geometry", None)
        shutil.rmtree(package_root, ignore_errors=True)


if __name__ == "__main__":
    main()
