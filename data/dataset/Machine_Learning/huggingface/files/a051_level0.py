def toggle_bits_except_first_last(n: int) -> int:
    """
    Toggles all bits of the given number except the first and the last bit.

    Parameters:
    n (int): The input number.

    Returns:
    int: The number with toggled bits (except first and last).
    """
    # Edge case: If the number is 0 or 1, there are no bits to toggle
    if n == 0 or n == 1:
        return n

    # Calculate the number of bits in the number
    num_bits = n.bit_length()

    # Edge case: If the number has only 1 or 2 bits, return the number as is
    if num_bits <= 2:
        return n

    # Create a mask to toggle all bits except the first and last
    # Example for 5 bits: 01110 (binary)
    mask = (1 << (num_bits - 1)) - 2  # 2^(num_bits-1) - 2

    # Toggle the bits using XOR with the mask
    result = n ^ mask

    return result


# Test cases
if __name__ == "__main__":
    test_cases = [
        0b101010,  # Binary: 101010, Expected: 110101
        0b1111,    # Binary: 1111, Expected: 1001
        0b1,       # Binary: 1, Expected: 1
        0b0,       # Binary: 0, Expected: 0
        0b10,      # Binary: 10, Expected: 10
        0b101,     # Binary: 101, Expected: 111
    ]

    for num in test_cases:
        print(f"Input: {bin(num)}")
        result = toggle_bits_except_first_last(num)
        print(f"Output: {bin(result)}")
        print("---")
