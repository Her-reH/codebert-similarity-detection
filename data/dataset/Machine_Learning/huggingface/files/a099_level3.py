def zigzag(n, k):
    # Check if both n and k are zero
    if (n == 0 and k == 0):
        # Return 1 as base case
        return 1
    # If k is zero, return 0
    if (k == 0):
        return 0
    # Recursively compute the zigzag value
    return zigzag(n, k - 1) + zigzag(n - 1, n - k)
