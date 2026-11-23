def cal_sum(n):
    # Initialize variables for the sequence
    a = 3
    b = 0
    c = 2
    
    # Handle base cases for n = 0, 1, and 2
    if n == 0:
        return 3
    if n == 1:
        return 3
    if n == 2:
        return 5
    
    # Initialize the sum with the value for n = 2
    sum = 5
    
    # Calculate the sum for n > 2
    while n > 2:
        # Compute the next term in the sequence
        d = a + b
        # Add the new term to the sum
        sum = sum + d
        # Update the sequence variables
        a = b
        b = c
        c = d
        # Decrement n
        n = n - 1
    
    # Return the final sum
    return sum
