"""Tests for utility functions."""

import pytest

from app.utils import add, divide, multiply, subtract


class TestCalculatorFunctions:
    """Test suite for calculator utility functions."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        assert add(2, 3) == 5

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        assert add(-2, -3) == -5

    def test_add_mixed_numbers(self):
        """Test adding positive and negative numbers."""
        assert add(5, -3) == 2

    def test_add_decimals(self):
        """Test adding decimal numbers."""
        assert add(1.5, 2.5) == 4.0

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        assert subtract(5, 3) == 2

    def test_subtract_negative_numbers(self):
        """Test subtracting negative numbers."""
        assert subtract(-5, -3) == -2

    def test_subtract_mixed_numbers(self):
        """Test subtracting positive and negative numbers."""
        assert subtract(5, -3) == 8

    def test_subtract_decimals(self):
        """Test subtracting decimal numbers."""
        assert subtract(5.5, 2.5) == 3.0

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        assert multiply(4, 5) == 20

    def test_multiply_by_zero(self):
        """Test multiplying by zero."""
        assert multiply(5, 0) == 0

    def test_multiply_negative_numbers(self):
        """Test multiplying negative numbers."""
        assert multiply(-4, -5) == 20

    def test_multiply_mixed_numbers(self):
        """Test multiplying positive and negative numbers."""
        assert multiply(4, -5) == -20

    def test_multiply_decimals(self):
        """Test multiplying decimal numbers."""
        assert multiply(2.5, 4.0) == 10.0

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        assert divide(10, 2) == 5

    def test_divide_negative_numbers(self):
        """Test dividing negative numbers."""
        assert divide(-10, -2) == 5

    def test_divide_mixed_numbers(self):
        """Test dividing positive and negative numbers."""
        assert divide(10, -2) == -5

    def test_divide_decimals(self):
        """Test dividing decimal numbers."""
        assert divide(10.0, 2.0) == 5.0

    def test_divide_by_zero(self):
        """Test dividing by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_divide_result_less_than_one(self):
        """Test dividing numbers that result in less than 1."""
        assert divide(1, 2) == 0.5
