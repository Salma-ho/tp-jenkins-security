import pytest
from app import add, multiply

def test_add():
    """Test the add function"""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(-5, -3) == -8

def test_multiply():
    """Test the multiply function"""
    assert multiply(2, 3) == 6
    assert multiply(4, 5) == 20
    assert multiply(0, 10) == 0
    assert multiply(-2, 3) == -6
    assert multiply(-2, -3) == 6

def test_add_float():
    """Test the add function with float numbers"""
    assert add(2.5, 3.5) == 6.0
    assert add(-1.5, 1.5) == 0.0

def test_multiply_float():
    """Test the multiply function with float numbers"""
    assert multiply(2.5, 4) == 10.0
    assert multiply(-2.5, 2) == -5.0
