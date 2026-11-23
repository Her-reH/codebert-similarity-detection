def sum_of_fifth_power_of_odd_numbers(n: int) -> int:
    """
    Calculate the sum of the fifth power of the first n odd natural numbers.

    Parameters:
    n (int): The number of odd natural numbers to consider.

    Returns:
    int: The sum of the fifth power of the first n odd natural numbers.
    """
    # Edge case: If n is less than or equal to 0, return 0
    if n <= 0:
        return 0

    total_sum = 0  # Initialize the sum to 0

    # Iterate through the first n odd natural numbers
    for i in range(1, 2 * n, 2):
        # Calculate the fifth power of the current odd number and add it to the total sum
        total_sum += i**5

    return total_sum


# Test cases to verify the function
if __name__ == "__main__":
    # Test case 1: n = 1 (first odd number is 1)
    print("Test case 1:", sum_of_fifth_power_of_odd_numbers(1))  # Expected: 1^5 = 1

    # Test case 2: n = 2 (first two odd numbers are 1 and 3)
    print("Test case 2:", sum_of_fifth_power_of_odd_numbers(2))  # Expected: 1^5 + 3^5 = 1 + 243 = 244

    # Test case 3: n = 3 (first three odd numbers are 1, 3, and 5)
    print("Test case 3:", sum_of_fifth_power_of_odd_numbers(3))  # Expected: 1^5 + 3^5 + 5^5 = 1 + 243 + 3125 = 3369

    # Test case 4: n = 0 (edge case)
    print("Test case 4:", sum_of_fifth_power_of_odd_numbers(0))  # Expected: 0

    # Test case 5: n = 5 (first five odd numbers are 1, 3, 5, 7, 9)
    print("Test case 5:", sum_of_fifth_power_of_odd_numbers(5))  # Expected: 1^5 + 3^5 + 5^5 + 7^5 + 9^5 = 1 + 243 + 3125 + 16807 + 59049 = 79225
