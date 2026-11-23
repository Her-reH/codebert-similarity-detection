def sort_array(arr):
    """Sort an array consisting of only 0s, 1s, and 2s."""
    
    # Initialize pointers
    low = 0                  # Pointer for next position of 0
    mid = 0                  # Pointer for current element
    high = len(arr) - 1     # Pointer for next position of 2
    
    # Traverse the array with mid pointer
    while mid <= high:
        if arr[mid] == 0:
            # Swap if the current element is 0
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            # Move past 1
            mid += 1
        else:  # arr[mid] == 2
            # Swap if the current element is 2
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
            
    return arr

def main():
    # Test the function with a sample input
    test_array = [0, 1, 2, 0, 1, 2, 1, 0, 2]
    print("Original array:", test_array)
    sorted_array = sort_array(test_array)
    print("Sorted array:", sorted_array)

if __name__ == "__main__":
    main()
