import heapq

def delete_min_and_insert(heap, new_item):
    """
    Deletes the smallest element from the heap and inserts a new item.

    Parameters:
    heap (list): A list representing the heap (must be a valid min-heap).
    new_item (int or float): The new item to insert into the heap.

    Returns:
    list: The updated heap after deletion and insertion.
    """
    # Edge case: If the heap is empty, just insert the new item
    if not heap:
        heapq.heappush(heap, new_item)
        return heap

    # Delete the smallest element (root of the min-heap)
    heapq.heappop(heap)

    # Insert the new item into the heap
    heapq.heappush(heap, new_item)

    return heap

# Example usage
if __name__ == "__main__":
    # Test case 1: Normal case
    heap1 = [1, 3, 5, 7, 9]
    print("Original heap:", heap1)
    updated_heap1 = delete_min_and_insert(heap1, 2)
    print("Updated heap:", updated_heap1)

    # Test case 2: Empty heap
    heap2 = []
    print("Original heap:", heap2)
    updated_heap2 = delete_min_and_insert(heap2, 10)
    print("Updated heap:", updated_heap2)

    # Test case 3: Single-element heap
    heap3 = [5]
    print("Original heap:", heap3)
    updated_heap3 = delete_min_and_insert(heap3, 3)
    print("Updated heap:", updated_heap3)
