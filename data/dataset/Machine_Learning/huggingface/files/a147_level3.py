def count_Num(n):
    # Check if n is 1, return 1 as the base case
    if (n == 1):
        return 1
    # Calculate the count using the formula 2^(n-2)
    count = pow(2, n - 2)
    # Return the computed count
    return count
