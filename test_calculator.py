# Unit tests for Quick-Calc
import pytest
from calculator import Calculator

calc = Calculator()

def test_addition():
    assert calc.add(5, 3) == 8

def test_subtraction():
    assert calc.subtract(10, 4) == 6

def test_multiplication():
    assert calc.multiply(6, 7) == 42

def test_division():
    assert calc.divide(8, 2) == 4

def test_negative_numbers():
    assert calc.add(-5, 2) == -3

def test_decimal_numbers():
    assert calc.add(2.5, 1.5) == 4.0

def test_large_numbers():
    assert calc.multiply(1000000, 5) == 5000000

def test_divide_by_zero():
    with pytest.raises(ValueError):
        calc.divide(10, 0)


# Integration Tests

def test_full_calculation_flow():
    result = calc.add(5, 3)
    assert result == 8

def test_clear_function():
    result = calc.clear()
    assert result == 0
