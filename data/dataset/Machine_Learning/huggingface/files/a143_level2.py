def find_Factorial_Divisible_By_Number(n): 
    counter = 1
    factorial = 1 
    for counter in range(1, n): 
        factorial = factorial * counter 
        if (factorial % n == 0): 
            break
    return counter
