def find_Nth_Digit(p, q, N):
    # Loop until we find the Nth digit
    while (N > 0):
        N -= 1  # Decrement N to track the position
        p *= 10  # Shift p to the left by one digit
        res = p // q  # Extract the current digit
        p %= q  # Update p to the remainder
    # Return the Nth digit
    return res
