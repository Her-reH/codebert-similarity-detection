def are_Equal(arr1, arr2, n, m):
    # Check if the lengths of the arrays are different
    if n != m:
        return False
    
    # Sort both arrays
    arr2.sort()
    arr1.sort()
    
    # Iterate through the arrays to compare elements
    for i in range(n):
        if arr1[i] != arr2[i]:
            return False
    
    # If all elements are equal, return True
    return True
