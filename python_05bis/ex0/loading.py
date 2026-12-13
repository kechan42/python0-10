import importlib


def pkg_check() -> None:
    checknum = 0
    print("REAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")
    try:
        pandas = importlib.import_module("pandas")
    except (ImportError, ModuleNotFoundError):
        print("Pandas is not installed in this environment.")
        checknum = -1
    try:
        numpy = importlib.import_module("numpy")
    except (ImportError, ModuleNotFoundError):
        print("Numpy is not installed in this environment.")
        checknum = -1
    if (checknum != -1):
        print(f"[OK] pandas ({pandas.__version__}) - Data manipulation ready")
        print(f"[OK] numpy ({numpy.__version__}) ", end='')
        print("- Numerical computation ready\n")
        print("pip vs Poetry:")
        print("  requirements.txt declares what to install; ", end='')
        print("pip resolves it at install time.")
        print("  pyproject.toml declares the same constraints, ", end='')
        print("and Poetry pins the resolved ", end='')
        print("versions in poetry.lock so every install is identical.\n")
        print("All reagents present and accounted for.")
    else:
        print("\nTo install required dependencies, ", end='')
        print("use 'pip install -r ex0/requirements.txt'")
        print("or use 'poetry install'.")


pkg_check()
