def binary_to_decimal(binary_str: str) -> int:
    """
    Convert a binary string to its decimal equivalent.

    Parameters:
    binary_str (str): A string representing a binary number (e.g., "1010").

    Returns:
    int: The decimal equivalent of the binary number.

    Raises:
    ValueError: If the input string contains characters other than '0' or '1'.
    """
    # Validate the input to ensure it's a valid binary string
    for char in binary_str:
        if char not in {'0', '1'}:
            raise ValueError("Input must be a binary string containing only '0's and '1's.")

    decimal_value = 0
    length = len(binary_str)

    # Iterate through each character in the binary string
    for i, char in enumerate(binary_str):
        # Calculate the power of 2 based on the position
        power = length - i - 1
        # Add the value of the current bit to the decimal value
        decimal_value += int(char) * (2 ** power)

    return decimal_value

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        "1010",  # 10
        "1111",  # 15
        "100000",  # 32
        "0",  # 0
        "1",  # 1
        "101010",  # 42
    ]

    for binary in test_cases:
        try:
            decimal = binary_to_decimal(binary)
            print(f"Binary: {binary} -> Decimal: {decimal}")
        except ValueError as e:
            print(f"Error: {e}")
