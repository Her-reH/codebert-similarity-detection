def min_Num(arr, n):
    # Initialize a counter for odd numbers
    odd = 0
    # Iterate through the array to count odd elements
    for i in range(n):
        if (arr[i] % 2):
            odd += 1
    # Check if the count of odd numbers is odd
    if (odd % 2):
        return 1
    # If not, return 2
    return 2
