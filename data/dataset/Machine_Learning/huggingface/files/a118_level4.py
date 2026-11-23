def sort_sublists(list1):
    # First sort by length, then by value
    list1.sort(key=len)
    list1.sort()
    return list1
