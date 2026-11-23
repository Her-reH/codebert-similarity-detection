def bell_number(n):
    """
    Calculate the nth Bell number using a different approach.
    :param n: The index of the Bell number to calculate
    :return: The nth Bell number
    """
    if n == 0:
        return 1
    
    # Initialize a list to store Bell numbers
    bell = [0] * (n + 1)
    bell[0] = 1  # Base case
    
    # Compute Bell numbers iteratively
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += binomial_coefficient(i - 1, j) * bell[j]
    
    return bell[n]

def binomial_coefficient(n, k):
    """
    Calculate the binomial coefficient C(n, k).
    :param n: Total number of items
    :param k: Number of items to choose
    :return: The binomial coefficient C(n, k)
    """
    if k > n - k:
        k = n - k
    result = 1
    for i in range(k):
        result = result * (n - i) // (i + 1)
    return result
