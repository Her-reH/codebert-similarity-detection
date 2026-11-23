def min_length_sublist(arr):
    # Handle edge case for empty list
    if not arr:
        return 0

    # Step 1: Identify the unique elements
    unique_elements = set(arr)
    unique_count = len(unique_elements)

    # Step 2: Initialize variables for the sliding window
    left = 0
    right = 0
    current_count = {}
    min_length = float('inf')  # Start with infinity for minimum length

    # Step 3: Expand the right pointer to include elements in the window
    while right < len(arr):
        # Include the current element in the count
        current_count[arr[right]] = current_count.get(arr[right], 0) + 1
        right += 1
        
        # Step 4: Check if we have all unique elements in the current window
        while len(current_count) == unique_count:
            # Update the minimum length of the sublist
            min_length = min(min_length, right - left)

            # Step 5: Move the left pointer to try and reduce the size of the window
            current_count[arr[left]] -= 1
            if current_count[arr[left]] == 0:
                del current_count[arr[left]]  # Remove the element if count is zero
            left += 1

    # Step 6: Return the minimum length found, or 0 if no valid sublist was found
    return min_length if min_length != float('inf') else 0

def main():
    # Test the function with an example input
    arr = [1, 2, 2, 3, 1, 4, 3]
    print(f"The minimum length of sublist containing all unique elements is: {min_length_sublist(arr)}")

if __name__ == "__main__":
    main()
