def sum_of_digits(number: int) -> int:
    """
    Compute the sum of digits of a given number.

    Parameters:
    number (int): The number whose digits are to be summed.

    Returns:
    int: The sum of the digits of the number.
    """
    # Handle negative numbers by taking their absolute value
    number = abs(number)
    # Initialize sum to 0
    digit_sum = 0
    # Iterate through each digit in the number
    while number > 0:
        digit_sum += number % 10  # Add the last digit to the sum
        number //= 10             # Remove the last digit
    return digit_sum


def sum_of_digits_list(numbers: list) -> list:
    """
    Compute the sum of digits for each number in a given list.

    Parameters:
    numbers (list): A list of integers.

    Returns:
    list: A list of sums of digits for each number in the input list.
    """
    # Handle edge case: empty list
    if not numbers:
        return []
    # Use list comprehension to compute the sum of digits for each number
    return [sum_of_digits(num) for num in numbers]


# Example usage
if __name__ == "__main__":
    test_cases = [
        [123, 456, 789],  # Normal case
        [0, 10, 100],     # Numbers with zeros
        [-123, -456],     # Negative numbers
        [],               # Empty list
        [999],            # Single number with repeating digits
    ]

    for test in test_cases:
        result = sum_of_digits_list(test)
        print(f"Input: {test}")
        print(f"Sum of digits: {result}")
        print("---")
