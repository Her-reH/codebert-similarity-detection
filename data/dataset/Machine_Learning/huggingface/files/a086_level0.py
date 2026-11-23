def count_hexadecimal_numbers(start: int, end: int) -> int:
    """
    Counts the number of hexadecimal numbers in a given range [start, end].

    Parameters:
    start (int): The start of the range (inclusive).
    end (int): The end of the range (inclusive).

    Returns:
    int: The count of hexadecimal numbers in the range.
    """
    # Validate input: ensure start and end are non-negative integers
    if not (isinstance(start, int) and isinstance(end, int)):
        raise ValueError("Start and end must be integers.")
    if start < 0 or end < 0:
        raise ValueError("Start and end must be non-negative integers.")
    if start > end:
        raise ValueError("Start must be less than or equal to end.")

    # Initialize a counter for hexadecimal numbers
    hex_count = 0

    # Iterate through the range and count numbers that are valid hexadecimal
    for num in range(start, end + 1):
        try:
            # Convert the number to a hexadecimal string and back to an integer
            # If it succeeds, it's a valid hexadecimal number
            int(hex(num), 16)
            hex_count += 1
        except ValueError:
            # If conversion fails, it's not a valid hexadecimal number
            pass

    return hex_count


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (0, 10),  # Range with valid hexadecimal numbers
        (10, 20),  # Another range with valid hexadecimal numbers
        (-5, 5),  # Invalid range (negative start)
        (20, 10),  # Invalid range (start > end)
        (15, 15),  # Single number range
        (0, 255),  # Larger range
    ]

    for start, end in test_cases:
        try:
            count = count_hexadecimal_numbers(start, end)
            print(f"Range [{start}, {end}]: {count} hexadecimal numbers")
        except ValueError as e:
            print(f"Range [{start}, {end}]: Error - {e}")
