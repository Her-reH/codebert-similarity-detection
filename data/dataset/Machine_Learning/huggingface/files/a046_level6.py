def find_insertion_index(sorted_list, target):
    """
    Find the index where the target should be inserted to maintain the sorted order.
    :param sorted_list: A sorted list of elements
    :param target: The element to insert
    :return: The insertion index
    """
    low, high = 0, len(sorted_list)
    while low < high:
        mid = (low + high) // 2
        if sorted_list[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low
