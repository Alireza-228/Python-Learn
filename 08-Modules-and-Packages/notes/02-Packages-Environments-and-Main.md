# Packages, Environments, and the Main Guard

A package organizes related modules in a directory. An `__init__.py` file is commonly used to mark a regular package and expose a public interface.

```text
measurement_tools/
    __init__.py
    conversions.py
    summaries.py
main.py
```

## Main guard

```python
def main():
    print("Program started")

if __name__ == "__main__":
    main()
```

The guarded code runs when the file is executed as the entry point, not when imported.

## Virtual environments and pip

```bash
python -m venv .venv
python -m pip install package-name
python -m pip freeze
```

Activate the environment using the command for your OS. Keep dependencies isolated and do not commit the environment directory.

**Practice:** create a two-module project and use a main guard in the entry-point script.