def odd_Num_Sum(n):
    # Initialize variables for counting and summing
    j = 0
    sm = 0
    # Iterate through the range from 1 to n
    for i in range(1, n + 1):
        # Calculate the odd number
        j = (2 * i - 1)
        # Add the fifth power of the odd number to the sum
        sm = sm + (j * j * j * j * j)
    # Return the final sum
    return sm
