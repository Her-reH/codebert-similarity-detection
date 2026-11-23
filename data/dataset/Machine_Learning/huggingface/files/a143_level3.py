def first_Factorial_Divisible_Number(x):
    # Initialize variables for iteration and factorial calculation
    i = 1
    fact = 1
    # Loop through numbers from 1 to x-1
    for i in range(1, x):
        # Compute the factorial of i
        fact = fact * i
        # Check if the factorial is divisible by x
        if (fact % x == 0):
            # If divisible, exit the loop
            break
    # Return the smallest i where i! is divisible by x
    return i
