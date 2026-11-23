def is_subset(arr1, m, arr2, n):
    # Create a set to store elements from the first array
    hashset = set()
    
    # Add all elements of arr1 to the set
    for i in range(0, m):
        hashset.add(arr1[i])
    
    # Check if all elements of arr2 are in the set
    for i in range(0, n):
        if arr2[i] in hashset:
            # If the element is found, continue checking
            continue
        else:
            # If any element is not found, return False
            return False
    
    # If all elements are found, return True
    return True
