def last_Digit_Factorial(n):
    # Handle the case when n is 0
    if (n == 0): return 1
    # Handle cases when n is 1 or 2
    elif (n <= 2): return n
    # Handle the case when n is 3
    elif (n == 3): return 6
    # Handle the case when n is 4
    elif (n == 4): return 4
    # For all other values of n, return 0
    else:
        return 0
