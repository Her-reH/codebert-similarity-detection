import heapq  # Import the heapq module for heap operations

def find_smallest_numbers(numbers: list, k: int) -> list:
    """
    Find the k smallest integers from a given list of numbers using the heap queue algorithm.

    Parameters:
    numbers (list): A list of integers.
    k (int): The number of smallest integers to find.

    Returns:
    list: A list containing the k smallest integers.
    """
    # Handle edge cases
    if not numbers or k <= 0:
        return []  # Return an empty list if the input list is empty or k is invalid
    if k >= len(numbers):
        return sorted(numbers)  # Return the sorted list if k is greater than or equal to the list length

    # Use heapq to find the k smallest numbers
    # heapq.nsmallest returns the k smallest elements in ascending order
    smallest_numbers = heapq.nsmallest(k, numbers)
    return smallest_numbers

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([4, 1, 7, 3, 9, 2], 3),  # Normal case
        ([], 2),                  # Empty list
        ([5, 3, 8], 5),           # k is larger than the list length
        ([1, 1, 1, 1], 2),        # All elements are the same
        ([10], 1),                # Single element
        ([6, 2, 8, 4, 5], 0)      # k is zero
    ]

    for numbers, k in test_cases:
        result = find_smallest_numbers(numbers, k)
        print(f"Input: {numbers}, k: {k}")
        print(f"Smallest {k} numbers: {result}")
        print("---")
