def sum_even_and_even_index(arr, n):
    # Initialize index and sum variables
    i = 0
    sum = 0
    # Loop through the array with a step of 2
    for i in range(0, n, 2):
        # Check if the element at even index is even
        if (arr[i] % 2 == 0):
            # Add the even element to the sum
            sum += arr[i]
    # Return the computed sum
    return sum
