def find_divisible_numbers(start: int, end: int) -> list[int]:
    """
    Find all numbers within a given range where every number is divisible by every digit it contains.

    Parameters:
    start (int): The start of the range (inclusive).
    end (int): The end of the range (inclusive).

    Returns:
    list[int]: A list of numbers that satisfy the condition.
    """
    def is_divisible_by_all_digits(number: int) -> bool:
        """
        Check if a number is divisible by every digit it contains.

        Parameters:
        number (int): The number to check.

        Returns:
        bool: True if divisible by all digits, False otherwise.
        """
        # Convert the number to a string to iterate through its digits
        for digit_char in str(number):
            digit = int(digit_char)
            # Skip if the digit is 0 (division by zero is undefined)
            if digit == 0:
                return False
            # Check if the number is not divisible by the digit
            if number % digit != 0:
                return False
        return True

    # Validate the range
    if start > end:
        raise ValueError("Start of the range must be less than or equal to the end.")

    # Find all numbers in the range that satisfy the condition
    result = []
    for number in range(start, end + 1):
        if is_divisible_by_all_digits(number):
            result.append(number)

    return result


# Example usage
if __name__ == "__main__":
    # Test cases
    test_ranges = [
        (1, 20),       # Small range
        (100, 150),    # Medium range
        (1000, 1010),  # Narrow range
        (10, 10),      # Single number range
        (0, 10),       # Range including 0
        (20, 10),      # Invalid range (start > end)
    ]

    for start, end in test_ranges:
        try:
            result = find_divisible_numbers(start, end)
            print(f"Range: {start}-{end}")
            print(f"Numbers divisible by all their digits: {result}")
            print("---")
        except ValueError as e:
            print(f"Range: {start}-{end}")
            print(f"Error: {e}")
            print("---")
