from decimal import Decimal, getcontext

def find_nth_digit_in_fraction(numerator: int, denominator: int, n: int) -> int:
    """
    Find the nth digit in the fractional part of the division of two numbers.

    Parameters:
    numerator (int): The numerator of the fraction.
    denominator (int): The denominator of the fraction.
    n (int): The position of the digit to find (1-based index).

    Returns:
    int: The nth digit in the fractional part, or -1 if invalid.
    """
    # Handle division by zero
    if denominator == 0:
        raise ValueError("Denominator cannot be zero.")

    # Handle negative numbers by focusing on absolute values
    numerator = abs(numerator)
    denominator = abs(denominator)

    # Set precision to ensure we capture enough digits
    getcontext().prec = n + 10  # Extra precision to handle repeating decimals

    # Perform the division and get the fractional part
    result = Decimal(numerator) / Decimal(denominator)
    fractional_part = str(result).split('.')[-1]  # Extract digits after the decimal point

    # Handle cases where the division is exact (no fractional part)
    if not fractional_part:
        return -1

    # Check if n is within the length of the fractional part
    if n > len(fractional_part):
        return -1

    # Return the nth digit (1-based index)
    return int(fractional_part[n - 1])

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (1, 2, 1),    # 0.5 → 5
        (1, 3, 2),    # 0.333... → 3
        (22, 7, 5),   # 3.142857... → 8
        (1, 7, 10),   # 0.1428571428... → 4
        (5, 4, 1),    # 1.25 → 2
        (1, 0, 1),    # Division by zero (error)
        (-1, 2, 1),   # -0.5 → 5 (handles negatives)
        (1, 2, 10),   # 0.5 → -1 (n exceeds fractional part length)
    ]

    for numerator, denominator, n in test_cases:
        try:
            result = find_nth_digit_in_fraction(numerator, denominator, n)
            print(f"Fraction: {numerator}/{denominator}, nth digit ({n}): {result}")
        except ValueError as e:
            print(f"Fraction: {numerator}/{denominator}, Error: {e}")
