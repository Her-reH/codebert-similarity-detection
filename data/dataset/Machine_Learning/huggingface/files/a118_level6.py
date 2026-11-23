def sort_sublists(list1):
    # Sort the sublists by length first
    sorted_by_length = sorted(list1, key=lambda x: len(x))
    # Then sort the sublists lexicographically
    sorted_lexicographically = sorted(sorted_by_length)
    return sorted_lexicographically
