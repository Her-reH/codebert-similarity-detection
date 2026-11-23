def count_numbers_with_bits_set(n: int, max_num: int) -> int:
    """
    Count numbers where both the 0th and nth bits are set.

    Parameters:
    n (int): The nth bit to check (0-based index).
    max_num (int): The maximum number to check up to.

    Returns:
    int: The count of numbers where both the 0th and nth bits are set.
    """
    # Edge case: If n is 0, only the 0th bit needs to be set
    if n == 0:
        return sum(1 for num in range(max_num + 1) if num & 1)

    # Create a mask where the 0th and nth bits are set
    mask = (1 << n) | 1  # (1 << n) sets the nth bit, | 1 sets the 0th bit

    # Count numbers where the mask matches the number's bits
    count = 0
    for num in range(max_num + 1):
        if (num & mask) == mask:
            count += 1

    return count


# Example usage
if __name__ == "__main__":
    n = 3
    max_num = 15
    result = count_numbers_with_bits_set(n, max_num)
    print(f"Count of numbers with 0th and {n}th bits set (up to {max_num}): {result}")
