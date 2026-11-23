def sort_sublists(list1):
    # First, sort the sublists in ascending order
    list1.sort()
    # Then, sort the sublists based on their lengths
    list1.sort(key=len)
    # Return the sorted list
    return list1
