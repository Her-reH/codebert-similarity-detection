def octal_to_decimal(octal: str) -> int:
    """
    Convert an octal number (as a string) to its decimal equivalent.

    Parameters:
    octal (str): A string representing an octal number.

    Returns:
    int: The decimal equivalent of the octal number.

    Raises:
    ValueError: If the input is not a valid octal number.
    """
    # Check if the input is a valid octal number
    if not octal.isdigit() or any(char not in '01234567' for char in octal):
        raise ValueError("Invalid octal number. Only digits 0-7 are allowed.")

    decimal = 0
    length = len(octal)

    # Iterate through each digit of the octal number
    for i, digit in enumerate(octal):
        # Convert the character to an integer
        digit_value = int(digit)
        # Calculate the power of 8 based on the digit's position
        power = length - i - 1
        # Add the contribution of this digit to the decimal value
        decimal += digit_value * (8 ** power)

    return decimal


# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        "12",       # Valid octal number
        "7",        # Single-digit octal
        "0",        # Edge case: zero
        "1234567",  # Larger octal number
        "10",       # Octal 10 is decimal 8
        "777",      # Octal 777 is decimal 511
        "8",        # Invalid octal (should raise ValueError)
        "1a2",      # Invalid octal (should raise ValueError)
    ]

    for test in test_cases:
        try:
            result = octal_to_decimal(test)
            print(f"Octal: {test} -> Decimal: {result}")
        except ValueError as e:
            print(f"Octal: {test} -> Error: {e}")
