# Python OOP Mini-Project

This repository is a compact Python 3 mini-project that demonstrates a few core object-oriented programming concepts:

- instance, class, and static methods
- class attributes and instance behavior
- factory methods
- object creation with `__new__` and `__init__`

## Project Layout

- `demo.py`: method types on a single class
- `dog.py`: basic instance data and behavior
- `pizza.py`: mutable state, classmethod factories, and a static lookup
- `point.py`: object construction lifecycle
- `showcase.py`: runnable script that demonstrates all examples together
- `tests/test_examples.py`: `unittest` coverage for the project

## Run The Demo

```bash
python3 showcase.py
```

## Run The Tests

```bash
python3 -m unittest discover -s tests -v
```
