# Session Log: Python OOP Enhancements
**Date:** Tuesday, March 31, 2026

## Overview
During this session, we expanded the Python OOP Mini-Project to demonstrate more advanced concepts including Inheritance, Polymorphism, and the Factory Pattern.

## Changes Implemented

### 1. `pizza.py` (Factory Pattern)
- Added a `brooklyn()` class method to the `Pizza` class.
- This serves as a factory method that returns a pre-configured `Pizza` instance with mozzarella, tomato sauce, and pepperoni.

### 2. `dog.py` (Inheritance & Instance State)
- **Attribute Update**: Added a `breed` attribute to the base `Dog` class.
- **String Representation**: Updated `__str__` to include the breed (e.g., "Fido is a 4-year-old mixed-breed").
- **Subclassing**: Created a `ChowChow` subclass that inherits from `Dog`.
- **Method Overriding (Polymorphism)**:
    - Overrode `__init__` to automatically set the breed to "Chow Chow".
    - Overrode `speak()` to provide a distinctive "gruff" bark.

### 3. `showcase.py` (Orchestration)
- Updated the demo to use the new Brooklyn pizza.
- Reorganized the output to give `ChowChow` its own section, showing how it shares the same `species` class attribute as `Dog` while exhibiting unique behavior.

### 4. `tests/test_examples.py` (Validation)
- Added `test_brooklyn_factory` to verify the new pizza preset.
- Added `test_chow_chow_inheritance` to verify that the subclass correctly inherits state and overrides behavior.
- Updated existing tests to accommodate the new `breed` parameter in the `Dog` constructor.

## Concepts Demonstrated
- **Class Methods (`@classmethod`)**: Used for factory methods.
- **Static Methods (`@staticmethod`)**: Used for utility lookups.
- **Inheritance**: `ChowChow` inheriting from `Dog`.
- **Polymorphism**: The `speak()` method behaving differently across classes.
- **Super()**: Used in `ChowChow.__init__` to leverage the parent class's initialization logic.

## Verification
- **Demo Execution**: `python3 showcase.py` confirms all examples run as expected.
- **Test Suite**: `python3 -m unittest discover -s tests -v` passes with 9 total tests.
