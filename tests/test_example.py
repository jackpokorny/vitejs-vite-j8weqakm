"""Tests for the example module."""

import pytest

from src.example import add_numbers, greet


class TestGreet:
    """Tests for the greet function."""

    def test_greet_with_valid_name(self) -> None:
        """Test greeting with a valid name."""
        result = greet("Alice")
        assert result == "Hello, Alice!"

    def test_greet_with_empty_string(self) -> None:
        """Test greeting with an empty string raises ValueError."""
        with pytest.raises(ValueError, match="Name cannot be empty"):
            greet("")


class TestAddNumbers:
    """Tests for the add_numbers function."""

    def test_add_positive_numbers(self) -> None:
        """Test adding two positive numbers."""
        result = add_numbers(2, 3)
        assert result == 5

    def test_add_negative_numbers(self) -> None:
        """Test adding two negative numbers."""
        result = add_numbers(-2, -3)
        assert result == -5

    def test_add_mixed_numbers(self) -> None:
        """Test adding positive and negative numbers."""
        result = add_numbers(5, -3)
        assert result == 2
