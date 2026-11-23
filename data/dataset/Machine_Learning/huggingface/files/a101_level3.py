def is_Product_Even(arr, n):
    # Iterate through the array to check for even numbers
    for i in range(0, n):
        # If an even number is found, return True
        if ((arr[i] & 1) == 0):
            return True
    # If no even numbers are found, return False
    return False
