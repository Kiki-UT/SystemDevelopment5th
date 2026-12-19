"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_add_invalid_first_input(self):
        """Test adding with an invalid first input."""
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.add(calc.MAX_VALUE + 1, 2)

    def test_add_invalid_second_input(self):
        """Test adding with an invalid second input."""
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.add(2, calc.MAX_VALUE + 1)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_invalid_first_input(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.subtract(calc.MAX_VALUE + 1, 2)

    def test_subtract_invalid_second_input(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.subtract(2, calc.MAX_VALUE + 1)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 15

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 6
        b = 3
        expected = 2

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_invalid_first_input(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.divide(calc.MAX_VALUE + 1, 2)

    def test_divide_invalid_second_input(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.divide(2, calc.MAX_VALUE + 1)


class TestDivideByZero:
    """Tests for the divide method."""

    def test_divide_by_zero(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0

        # Act and Assert
        with pytest.raises(ValueError,
            match="Cannot divide by zero"):
            calc.divide(a, b)


class TestInvalidInput:

    def test_input_above_max_value(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc._validate_input(1000001)

    def test_input_below_min_value(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc._validate_input(-1000001)


