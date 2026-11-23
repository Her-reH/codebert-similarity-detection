def are_Equal(arr1, arr2, n, m):
    # Check if the lengths of the two arrays are different
    if (n != m):
        return False
    # Sort both arrays to compare their elements
    arr1.sort()
    arr2.sort()
    # Iterate through the arrays and compare each element
    for i in range(0, n - 1):
        if (arr1[i] != arr2[i]):
            return False
    # If all elements are equal, return True
    return True
