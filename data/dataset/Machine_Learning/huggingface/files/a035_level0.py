def count_odd_set_bits(numbers: list[int]) -> int:
    """
    Count the number of integers in the list that have an odd number of set bits.

    Parameters:
    numbers (list[int]): A list of integers.

    Returns:
    int: The count of numbers with an odd number of set bits.
    """
    count = 0  # Initialize the count of numbers with odd set bits

    for num in numbers:
        # Convert the number to binary and count the number of '1's
        set_bits = bin(num).count('1')
        # Check if the count of set bits is odd
        if set_bits % 2 != 0:
            count += 1

    return count


# Test cases
if __name__ == "__main__":
    # Test case 1: Normal case
    test1 = [1, 2, 3, 4, 5]
    print(f"Test 1: {test1} -> {count_odd_set_bits(test1)}")  # Expected: 3 (1, 3, 5)

    # Test case 2: Empty list
    test2 = []
    print(f"Test 2: {test2} -> {count_odd_set_bits(test2)}")  # Expected: 0

    # Test case 3: Single number with odd set bits
    test3 = [7]
    print(f"Test 3: {test3} -> {count_odd_set_bits(test3)}")  # Expected: 1

    # Test case 4: Single number with even set bits
    test4 = [6]
    print(f"Test 4: {test4} -> {count_odd_set_bits(test4)}")  # Expected: 0

    # Test case 5: All numbers with even set bits
    test5 = [2, 4, 8, 16]
    print(f"Test 5: {test5} -> {count_odd_set_bits(test5)}")  # Expected: 0

    # Test case 6: All numbers with odd set bits
    test6 = [1, 3, 7, 15]
    print(f"Test 6: {test6} -> {count_odd_set_bits(test6)}")  # Expected: 4
