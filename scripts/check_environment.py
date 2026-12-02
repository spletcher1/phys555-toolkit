"""Phys 555 environment check.

Run this with:

    uv run python scripts/check_environment.py

It answers three questions every computational project starts with:
  1. Which Python is actually running my code?
  2. Is it the one that belongs to THIS project?
  3. Are the packages I need installed?

A "missing package" result is not a failure -- it is the environment
telling you the reagent list needs another item. The fix is one command,
and this script prints it for you.
"""

import importlib.util
import sys
from pathlib import Path

# Packages this course expects in every project environment.
REQUIRED = ["numpy", "pandas", "matplotlib", "ipykernel"]


def main() -> None:
    print("=" * 60)
    print("Phys 555 environment check")
    print("=" * 60)

    # --- Question 1: which Python is running? -------------------
    version = sys.version.split()[0]
    exe = Path(sys.executable)
    print(f"\nPython version:    {version}")
    print(f"Python executable: {exe}")

    # --- Question 2: is it this project's Python? ----------------
    project_root = Path(__file__).resolve().parent.parent
    in_project_venv = str(project_root / ".venv") in str(exe)
    if in_project_venv:
        print("Environment:       OK - running inside this project's .venv")
    else:
        print("Environment:       WARNING - this is NOT the project .venv!")
        print("                   Did you run with 'uv run python ...'?")

    # --- Question 3: are the packages installed? -----------------
    print(f"\nChecking {len(REQUIRED)} required packages:\n")
    missing = []
    for name in REQUIRED:
        if importlib.util.find_spec(name) is not None:
            print(f"   [ok]      {name}")
        else:
            print(f"   [MISSING] {name}")
            missing.append(name)

    # --- Verdict -------------------------------------------------
    print()
    print("-" * 60)
    if missing:
        print(f"{len(missing)} package(s) missing. This is expected the")
        print("first time! Add them to the project with:\n")
        print(f"   uv add {' '.join(missing)}\n")
        print("...then run this check again.")
    elif not in_project_venv:
        print("Packages are all present, but check the environment")
        print("warning above before continuing.")
    else:
        print("ALL CHECKS PASSED. Your project environment works.")
        print("Next: open notebooks/01_first_plot.ipynb in Cursor and")
        print("select this project's .venv as the kernel.")
    print("-" * 60)


if __name__ == "__main__":
    main()
