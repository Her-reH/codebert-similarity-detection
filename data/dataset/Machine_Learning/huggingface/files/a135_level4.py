def newman_prime(n):
    # Base cases for n = 0 or n = 1
    if n <= 1:
        return 1
    
    # Recursive calculation with reordered statements
    previous_term = newman_prime(n - 1)
    second_previous_term = newman_prime(n - 2)
    
    return 2 * previous_term + second_previous_term
