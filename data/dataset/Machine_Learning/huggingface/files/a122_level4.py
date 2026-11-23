def find_Max_Num(arr, n):
    # Sort the array in descending order
    arr.sort(reverse=True)
    
    # Initialize the result with the first element
    result = arr[0]
    
    # Iterate through the remaining elements
    for i in range(1, n):
        # Update the result by appending the next digit
        result = result * 10 + arr[i]
    
    # Return the final result
    return result
