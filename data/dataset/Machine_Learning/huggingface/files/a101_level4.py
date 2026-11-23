def is_Product_Even(arr, n):
    # Iterate through the array
    for i in range(n):
        # Check if the current element is even
        if (arr[i] & 1) == 0:
            return True
    # If no even element is found, return False
    return False
