def hamming_Distance(n1, n2):
    # Calculate the XOR of the two numbers
    xor_result = n1 ^ n2
    # Initialize the count of set bits
    count = 0
    # Iterate until the XOR result becomes zero
    while xor_result != 0:
        # Check the least significant bit and add to count
        count += xor_result & 1
        # Right shift the XOR result by 1
        xor_result >>= 1
    # Return the total count of set bits
    return count
