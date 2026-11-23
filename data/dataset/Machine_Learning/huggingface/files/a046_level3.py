import bisect

def left_insertion(a, x):
    # Find the position to insert x in list a to maintain sorted order
    i = bisect.bisect_left(a, x)
    # Return the insertion index
    return i
