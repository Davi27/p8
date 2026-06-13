import sys
import site
import os


def main() -> None:
    if sys.prefix == sys.base_prefix:
        print("\nMATRIX STATUS: You're still plugged in\n")
        print("Current Python:", sys.executable)
        print("Current Environment: None detected")
        print()
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print(sys.base_prefix)
        print("To enter the construct, run:")
        print("python3 -m venv matrix_env")
        print("source matrix_env/bin/activate")
        print()
        print("Then run this program again.")
    else:
        print("\nMATRIX STATUS: Welcome to the construc\n")
        print("Current Python:", sys.executable)
        print("Current Environment:", os.path.basename(sys.prefix))
        print(f"Environment Path: {sys.prefix}")
        print()
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system")
        print()
        print("Package installation path:")
        print(site.getsitepackages()[0])


if __name__ == "__main__":
    main()
