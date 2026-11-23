def is_subset(arr1, m, arr2, n):
    # Create a hashset to store elements of arr1
    hashset = set()
    
    # Add elements of arr1 to the hashset
    for i in range(0, m):
        hashset.add(arr1[i])
    
    # Check if all elements of arr2 are in arr1
    for i in range(0, n):
        if arr2[i] not in hashset:
            return False
    return True
