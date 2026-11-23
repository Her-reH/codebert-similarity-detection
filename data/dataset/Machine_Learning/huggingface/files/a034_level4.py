def find_remainder(arr, lens, n):
    # Initialize the result variable
    result = 1
    
    # Iterate through the array
    for index in range(lens):
        # Calculate the remainder of the current element
        remainder = arr[index] % n
        # Multiply the result with the remainder
        result = (result * remainder) % n
    
    # Return the final result
    return result % n
