def hamming_Distance(n1, n2):
    # Compute the XOR of the two numbers to find differing bits
    x = n1 ^ n2
    # Initialize a counter to track the number of set bits
    setBits = 0
    # Iterate through the bits of the XOR result
    while (x > 0):
        # Check if the least significant bit is set
        setBits += x & 1
        # Shift the bits to the right to process the next bit
        x >>= 1
    # Return the total count of differing bits
    return setBits
