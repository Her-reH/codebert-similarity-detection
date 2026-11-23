def ncr_modp(n, r, p):
    # Initialize a list to store binomial coefficients
    C = [0 for i in range(r+1)]
    # Set the first element to 1
    C[0] = 1
    # Iterate through each number up to n
    for i in range(1, n+1):
        # Update the coefficients in reverse order
        for j in range(min(i, r), 0, -1):
            # Compute the binomial coefficient modulo p
            C[j] = (C[j] + C[j-1]) % p
    # Return the result for the given r
    return C[r]
