def custom_print(msg: str) -> None:
    """Print a message to the console.

    Args:
        msg: The message to print
    """
    __builtins__.print(msg)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Extended Euclidean Algorithm (iterative version for better efficiency).

    Returns (gcd, x, y) such that a*x + b*y = gcd(a, b)

    Args:
        a: First integer
        b: Second integer

    Returns:
        Tuple containing (gcd, x, y) where:
        - gcd is the greatest common divisor of a and b
        - x, y are the Bézout coefficients satisfying a*x + b*y = gcd
    """
    # Handle negative inputs by working with absolute values
    # and adjusting signs at the end
    orig_a, orig_b = a, b
    a, b = abs(a), abs(b)

    # Initialize coefficients
    old_x, x = 1, 0
    old_y, y = 0, 1

    # Iterative version of the Euclidean algorithm
    while b != 0:
        quotient = a // b

        # Update a, b
        a, b = b, a % b

        # Update coefficients using the recurrence relation
        old_x, x = x, old_x - quotient * x
        old_y, y = y, old_y - quotient * y

    # Handle negative inputs by adjusting signs
    if orig_a < 0:
        old_x = -old_x
    if orig_b < 0:
        old_y = -old_y

    return a, old_x, old_y


def verify_extended_gcd(a: int, b: int, gcd: int, x: int, y: int) -> bool:
    """Verify that the extended GCD result is correct.

    Args:
        a: First original input
        b: Second original input
        gcd: Greatest common divisor result
        x: First Bézout coefficient
        y: Second Bézout coefficient

    Returns:
        True if a*x + b*y = gcd, False otherwise
    """
    return a * x + b * y == gcd


def main() -> None:
    # Test cases for the extended GCD algorithm
    test_cases = [
        (30, 18),
        (35, 15),
        (252, 105),
        (17, 13),
        (100, 25),
        (48, 18),
        # Test with larger numbers to show efficiency improvement
        (123456789, 987654321),
        (999999999, 123456789),
        # Test with negative numbers
        (-30, 18),
        (30, -18),
        (-30, -18),
    ]

    custom_print("Extended Euclidean Algorithm Results (Optimized Iterative Version):")
    custom_print("=" * 70)

    for a, b in test_cases:
        gcd, x, y = extended_gcd(a, b)
        is_valid = verify_extended_gcd(a, b, gcd, x, y)

        custom_print(f"a = {a}, b = {b}")
        custom_print(f"gcd({a}, {b}) = {gcd}")
        custom_print(f"Bézout coefficients: x = {x}, y = {y}")
        custom_print(f"Verification: {a} * {x} + {b} * {y} = {a * x + b * y} = {gcd}")
        custom_print(f"Valid: {is_valid}")
        custom_print("-" * 50)


if __name__ == "__main__":
    main()
