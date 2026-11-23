def decimal_to_binary(decimal: int) -> str:
    """
    Convert a given decimal number to its binary equivalent.

    Parameters:
    decimal (int): The decimal number to convert.

    Returns:
    str: The binary representation of the decimal number as a string.
    """
    # Handle edge case: if the input is 0, return "0"
    if decimal == 0:
        return "0"

    binary = ""  # Initialize an empty string to store the binary digits

    # Convert the decimal number to binary
    while decimal > 0:
        binary = str(decimal % 2) + binary  # Prepend the remainder to the binary string
        decimal = decimal // 2  # Update the decimal number by dividing it by 2

    return binary

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        0,      # Edge case: smallest input
        1,      # Edge case: smallest positive input
        10,     # Normal case
        255,    # Normal case
        -5,     # Edge case: negative input (handled implicitly as it will loop infinitely)
    ]

    for test in test_cases:
        try:
            result = decimal_to_binary(test)
            print(f"Decimal: {test} -> Binary: {result}")
        except Exception as e:
            print(f"Error converting {test}: {e}")
