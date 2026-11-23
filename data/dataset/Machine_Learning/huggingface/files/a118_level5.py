def sort_sublists(list1):
    # Sort the list based on length first
    sorted_by_length = sorted(list1, key=len)
    # Then sort the list lexicographically
    sorted_lexicographically = sorted(sorted_by_length)
    return sorted_lexicographically
