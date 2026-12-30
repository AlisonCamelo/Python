#!/usr/bin/env python3

import importlib


def loading() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print("")
    print("Checking dependencies:")

    reagents = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
    }
    all_loaded = True

    for name, description in reagents.items():
        try:
            module = importlib.import_module(name)
            print(f"[OK] {name} ({module.__version__}) - {description}")
        except ModuleNotFoundError:
            print(f"[MISSING] {name} - Not installed")
            all_loaded = False
    if all_loaded:
        print("")
        print("pip vs Poetry:")
        print(
            "requirements.txt declares what to install; "
            "pip resolves it at install time.")
        print(
            "pyproject.toml declares the same constraints, "
            "and Poetry pins the resolved")
        print("versions in poetry.lock so every install is identical.")
        print("")
        print("All reagents present and accounted for.")
    else:
        print("")
        print("To install missing reagents:")
        print("  With pip:    pip install -r ex0/requirements.txt")
        print("  With Poetry: cd ex0 && poetry install")


if __name__ == "__main__":
    loading()
