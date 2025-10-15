"""Tests for the extended GCD algorithm."""

import pytest

from src.main import extended_gcd, verify_extended_gcd


class TestExtendedGCD:
    """Test suite for the extended GCD algorithm."""

    def test_basic_cases(self) -> None:
        """Test basic GCD cases."""
        # Test case: gcd(30, 18) = 6
        gcd, x, y = extended_gcd(30, 18)
        assert gcd == 6
        assert verify_extended_gcd(30, 18, gcd, x, y)
        assert 30 * x + 18 * y == gcd

        # Test case: gcd(35, 15) = 5
        gcd, x, y = extended_gcd(35, 15)
        assert gcd == 5
        assert verify_extended_gcd(35, 15, gcd, x, y)
        assert 35 * x + 15 * y == gcd

    def test_coprime_numbers(self) -> None:
        """Test with coprime numbers (gcd = 1)."""
        # Test case: gcd(17, 13) = 1
        gcd, x, y = extended_gcd(17, 13)
        assert gcd == 1
        assert verify_extended_gcd(17, 13, gcd, x, y)
        assert 17 * x + 13 * y == 1

        # Test case: gcd(7, 5) = 1
        gcd, x, y = extended_gcd(7, 5)
        assert gcd == 1
        assert verify_extended_gcd(7, 5, gcd, x, y)
        assert 7 * x + 5 * y == 1

    def test_one_divides_other(self) -> None:
        """Test when one number divides the other."""
        # Test case: gcd(100, 25) = 25
        gcd, x, y = extended_gcd(100, 25)
        assert gcd == 25
        assert verify_extended_gcd(100, 25, gcd, x, y)
        assert 100 * x + 25 * y == gcd

        # Test case: gcd(48, 16) = 16
        gcd, x, y = extended_gcd(48, 16)
        assert gcd == 16
        assert verify_extended_gcd(48, 16, gcd, x, y)
        assert 48 * x + 16 * y == gcd

    def test_zero_cases(self) -> None:
        """Test edge cases with zero."""
        # Test case: gcd(42, 0) = 42
        gcd, x, y = extended_gcd(42, 0)
        assert gcd == 42
        assert x == 1
        assert y == 0
        assert verify_extended_gcd(42, 0, gcd, x, y)

        # Test case: gcd(0, 42) = 42
        gcd, x, y = extended_gcd(0, 42)
        assert gcd == 42
        assert x == 0
        assert y == 1
        assert verify_extended_gcd(0, 42, gcd, x, y)

    def test_negative_numbers(self) -> None:
        """Test with negative numbers."""
        # Test case: gcd(-30, 18)
        gcd, x, y = extended_gcd(-30, 18)
        assert gcd == 6
        assert verify_extended_gcd(-30, 18, gcd, x, y)
        assert (-30) * x + 18 * y == gcd

        # Test case: gcd(30, -18)
        gcd, x, y = extended_gcd(30, -18)
        assert gcd == 6
        assert verify_extended_gcd(30, -18, gcd, x, y)
        assert 30 * x + (-18) * y == gcd

        # Test case: gcd(-30, -18)
        gcd, x, y = extended_gcd(-30, -18)
        assert gcd == 6
        assert verify_extended_gcd(-30, -18, gcd, x, y)
        assert (-30) * x + (-18) * y == gcd

    def test_large_numbers(self) -> None:
        """Test with large numbers to verify efficiency."""
        # Test case: large numbers
        gcd, x, y = extended_gcd(123456789, 987654321)
        assert gcd > 0
        assert verify_extended_gcd(123456789, 987654321, gcd, x, y)
        assert 123456789 * x + 987654321 * y == gcd

        # Test case: very large numbers
        gcd, x, y = extended_gcd(999999999, 123456789)
        assert gcd > 0
        assert verify_extended_gcd(999999999, 123456789, gcd, x, y)
        assert 999999999 * x + 123456789 * y == gcd

    def test_identical_numbers(self) -> None:
        """Test with identical numbers."""
        # Test case: gcd(42, 42) = 42
        gcd, x, y = extended_gcd(42, 42)
        assert gcd == 42
        assert verify_extended_gcd(42, 42, gcd, x, y)
        assert 42 * x + 42 * y == gcd

    def test_parametrized_cases(self) -> None:
        """Test multiple cases using parametrized approach."""
        test_cases = [
            (252, 105, 21),
            (48, 18, 6),
            (120, 50, 10),
            (144, 60, 12),
            (1071, 462, 21),
        ]

        for a, b, expected_gcd in test_cases:
            gcd, x, y = extended_gcd(a, b)
            assert gcd == expected_gcd
            assert verify_extended_gcd(a, b, gcd, x, y)
            assert a * x + b * y == gcd

    def test_verify_function(self) -> None:
        """Test the verify_extended_gcd function specifically."""
        # Valid case
        assert verify_extended_gcd(30, 18, 6, -1, 2) is True

        # Invalid case
        assert verify_extended_gcd(30, 18, 6, 1, 1) is False

        # Another valid case
        assert verify_extended_gcd(35, 15, 5, -2, 5) is True

    def test_mathematical_properties(self) -> None:
        """Test mathematical properties of the extended GCD."""
        a, b = 48, 18
        gcd, x, y = extended_gcd(a, b)

        # The GCD should divide both numbers
        assert a % gcd == 0
        assert b % gcd == 0

        # The Bézout identity should hold
        assert a * x + b * y == gcd

        # Test commutativity property
        gcd2, x2, y2 = extended_gcd(b, a)
        assert gcd == gcd2
        assert verify_extended_gcd(b, a, gcd2, x2, y2)


@pytest.mark.parametrize(
    ("a", "b", "expected_gcd"),
    [
        (30, 18, 6),
        (35, 15, 5),
        (17, 13, 1),
        (100, 25, 25),
        (252, 105, 21),
        (48, 18, 6),
        (1071, 462, 21),
        (120, 50, 10),
    ],
)
def test_extended_gcd_parametrized(a: int, b: int, expected_gcd: int) -> None:
    """Parametrized test for extended GCD algorithm."""
    gcd, x, y = extended_gcd(a, b)
    assert gcd == expected_gcd
    assert verify_extended_gcd(a, b, gcd, x, y)
    assert a * x + b * y == gcd


@pytest.mark.parametrize(
    ("a", "b"),
    [
        (-30, 18),
        (30, -18),
        (-30, -18),
        (-17, -13),
        (-100, 25),
    ],
)
def test_negative_numbers_parametrized(a: int, b: int) -> None:
    """Parametrized test for negative numbers."""
    gcd, x, y = extended_gcd(a, b)
    assert gcd > 0  # GCD should always be positive
    assert verify_extended_gcd(a, b, gcd, x, y)
    assert a * x + b * y == gcd
