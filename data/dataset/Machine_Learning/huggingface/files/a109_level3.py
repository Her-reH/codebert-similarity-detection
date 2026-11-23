def sum_Of_Subarray_Prod(arr, n):
    # Initialize variables to store the final result and intermediate calculations
    ans = 0
    res = 0
    # Start iterating from the end of the array
    i = n - 1
    while (i >= 0):
        # Calculate the incremental product for the current element
        incr = arr[i] * (1 + res)
        # Add the incremental product to the final result
        ans += incr
        # Update the intermediate result for the next iteration
        res = incr
        # Move to the previous element in the array
        i -= 1
    # Return the computed sum of subarray products
    return ans
