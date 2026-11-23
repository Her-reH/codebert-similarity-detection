def sort_by_dnf(arr, n):
    # Initialize pointers for the three sections
    low = 0
    mid = 0
    high = n - 1
    
    # Traverse the array and sort elements
    while mid <= high:
        # If the current element is 0, swap it to the low section
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        # If the current element is 1, move to the next element
        elif arr[mid] == 1:
            mid += 1
        # If the current element is 2, swap it to the high section
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
    
    # Return the sorted array
    return arr
