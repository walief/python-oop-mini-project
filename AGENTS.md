# Repository Guidelines

## Project Structure & Module Organization

This is a compact Python 3.11+ project for teaching object-oriented programming. Source modules live at the repository root:

- `demo.py`: instance, class, and static methods.
- `dog.py`: instance state, inheritance, and method overriding through `Dog` and `ChowChow`.
- `pizza.py`: mutable state and classmethod factories.
- `point.py`: object creation through `__new__` and `__init__`.
- `showcase.py`: combines the examples into a runnable demonstration.

Tests live in `tests/test_examples.py`. `pyproject.toml` defines setuptools packaging and the supported Python version. `README.md` documents usage; `SESSION_LOG.md` records previous enhancements. There is no separate assets directory.

## Build, Test, and Development Commands

Run commands from the repository root:

- `python3 showcase.py`: run all demonstrations and inspect their output.
- `python3 -m unittest discover -s tests -v`: run the complete test suite with verbose results.
- `python3 -m pip install -e .`: optionally install the project in editable mode for development.

The examples and tests use the Python standard library; no third-party runtime or testing dependencies are required.

## Coding Style & Naming Conventions

Use four-space indentation, `snake_case` for functions, methods, and modules, and `PascalCase` for classes. Follow the existing double-quoted strings and short docstrings. Keep examples small and focused on the OOP concept they demonstrate. Use `self` for instance methods and `cls` for classmethods; factory methods should construct through `cls`.

No formatter or linter is configured. Follow the surrounding code and standard Python style. Add new root modules to `py-modules` in `pyproject.toml` when they should be packaged.

## Testing Guidelines

Use `unittest.TestCase`, test files named `test_*.py`, and methods named `test_<behavior>`. Cover changed behavior, including factory defaults, mutations, inheritance, and returned representations. Capture intentional console output with `io.StringIO` and `redirect_stdout`, as the `Point` tests do. Run the full suite before submitting changes. No numeric coverage threshold is configured.

## Commit & Pull Request Guidelines

Git history currently contains only `Initial commit of Python OOP project`, so no established commit convention exists. Use concise, descriptive subjects explaining the change. Pull requests should describe the affected OOP examples, explain behavior changes, link relevant issues, and report the test command and result. Update the README when usage changes.
