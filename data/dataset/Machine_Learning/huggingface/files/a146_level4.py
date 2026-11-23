def ncr_modp(n, r, p):
    # Initialize the array with zeros
    C = [0] * (r + 1)
    # Set the first element to 1
    C[0] = 1

    # Iterate through the range of n
    for i in range(1, n + 1):
        # Iterate through the range of min(i, r) in reverse order
        for j in range(min(i, r), 0, -1):
            # Update the value in the array
            C[j] = (C[j] + C[j - 1]) % p

    # Return the result
    return C[r]
