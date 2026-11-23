import bisect

def find_insertion_index(sorted_list, target):
    insertion_point = bisect.bisect_left(sorted_list, target)
    return insertion_point
