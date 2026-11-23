def zigzag(n, k):
    # Use a dictionary to store intermediate results (memoization)
    memo = {}

    # Helper function to compute the result iteratively
    def compute_zigzag(n, k):
        if (n == 0 and k == 0):
            return 1
        if (k == 0):
            return 0
        # Check if the result is already computed
        if (n, k) in memo:
            return memo[(n, k)]
        # Compute the result iteratively
        result = compute_zigzag(n, k - 1) + compute_zigzag(n - 1, n - k)
        # Store the result in the dictionary
        memo[(n, k)] = result
        return result

    return compute_zigzag(n, k)
