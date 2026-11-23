def min_Num(arr, n):
    odd_count = 0
    
    # Count the number of odd elements
    for index in range(n):
        if arr[index] % 2 != 0:
            odd_count += 1
    
    # Determine the return value based on odd count
    if odd_count % 2 != 0:
        return 1
    else:
        return 2
