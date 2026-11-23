def find_Max_Num(arr, n):
    # Sort the array in descending order to start with the largest digit
    arr.sort(reverse=True)
    # Initialize the result with the first element of the sorted array
    num = arr[0]
    # Iterate through the remaining elements to construct the maximum number
    for i in range(1, n):
        # Append the next digit to the result
        num = num * 10 + arr[i]
    # Return the final constructed number
    return num
