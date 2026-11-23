def catalan_number(n):
    """
    Calculate the nth Catalan number using dynamic programming.
    :param n: The index of the Catalan number to calculate
    :return: The nth Catalan number
    """
    if n <= 1:
        return 1
    
    # Initialize a list to store Catalan numbers
    catalan = [0] * (n + 1)
    catalan[0] = 1
    catalan[1] = 1
    
    # Fill the list using the dynamic programming approach
    for i in range(2, n + 1):
        catalan[i] = 0
        for j in range(i):
            catalan[i] += catalan[j] * catalan[i - j - 1]
    
    return catalan[n]
