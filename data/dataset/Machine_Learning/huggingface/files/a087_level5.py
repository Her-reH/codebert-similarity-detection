def is_subset(arr1, m, arr2, n):
    hashset = set(arr1[:m])  # Create a set directly from the first m elements of arr1
    for element in arr2[:n]:  # Iterate through the first n elements of arr2
        if element not in hashset:  # Check if the element is not in the hashset
            return False
    return True
