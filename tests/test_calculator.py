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


class TestSubtraction:
    """Tests for the subtract method."""

    @pytest.mark.parametrize("a, b, expected", [
        (5, 3, 2),
        (-5, -3, -2),
        (5, -3, 8),
        (-5, 3, -8),
        (5, 0, 5),
        (0, 5, -5),
        (2.5, 3.7, -1.2),
    ])
    def test_subtract(self, a, b, expected):
        """Subtract signed numbers, zero and decimals in operand order."""
        calc = Calculator()

        result = calc.subtract(a, b)

        assert result == pytest.approx(expected)


class TestMultiplication:
    """Tests for the multiply method."""

    @pytest.mark.parametrize("a, b, expected", [
        (5, 3, 15),
        (-5, -3, 15),
        (5, -3, -15),
        (-5, 3, -15),
        (5, 0, 0),
        (0, 5, 0),
        (2.5, 3.7, 9.25),
    ])
    def test_multiply(self, a, b, expected):
        """Multiply signed numbers, zero and decimals."""
        calc = Calculator()

        result = calc.multiply(a, b)

        assert result == pytest.approx(expected)


class TestDivision:
    """Tests for the divide method."""

    @pytest.mark.parametrize("a, b, expected", [
        (10, 2, 5),
        (-10, -2, 5),
        (10, -2, -5),
        (-10, 2, -5),
        (0, 5, 0),
        (5, 2, 2.5),
        (3.6, 1.2, 3),
    ])
    def test_divide(self, a, b, expected):
        """Divide signed numbers, zero and decimals without truncation."""
        calc = Calculator()

        result = calc.divide(a, b)

        assert result == pytest.approx(expected)

    @pytest.mark.parametrize("numerator", [5, 0])
    def test_divide_by_zero(self, numerator):
        """Explain the zero denominator even when the numerator is zero."""
        calc = Calculator()

        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(numerator, 0)


class TestInputValidation:
    """Check the input range for all arithmetic operations."""

    @pytest.mark.parametrize("operation", [
        Calculator.add, Calculator.subtract, Calculator.multiply, Calculator.divide,
    ])
    @pytest.mark.parametrize("a, b", [
        (1000001, 1),
        (-1000001, 1),
        (1, 1000001),
        (1, -1000001),
    ])
    def test_out_of_range(self, operation, a, b):
        """Reject either operand when it exceeds the allowed range."""
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            operation(calc, a, b)

    @pytest.mark.parametrize("invalid", [-1000001, 1000001])
    def test_error_identifies_invalid_operand_and_limits(self, invalid):
        """Show which input failed and which values are allowed."""
        calc = Calculator()

        with pytest.raises(InvalidInputException) as error:
            calc.add(1, invalid)

        assert str(error.value) == f"Input {invalid} is outside [-1000000, 1000000]"

    @pytest.mark.parametrize("operation, a, b, expected", [
        (Calculator.add, 1000000, 1000000, 2000000),
        (Calculator.add, -1000000, -1000000, -2000000),
        (Calculator.subtract, 1000000, -1000000, 2000000),
        (Calculator.subtract, -1000000, 1000000, -2000000),
        (Calculator.multiply, 1000000, -1000000, -1000000000000),
        (Calculator.multiply, -1000000, 1000000, -1000000000000),
        (Calculator.divide, 1000000, -1000000, -1),
        (Calculator.divide, -1000000, 1000000, -1),
    ])
    def test_inclusive_limits(self, operation, a, b, expected):
        """Accept both endpoints even when the result exceeds the input range."""
        calc = Calculator()

        result = operation(calc, a, b)

        assert result == expected
