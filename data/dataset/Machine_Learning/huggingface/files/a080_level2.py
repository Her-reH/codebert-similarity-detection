import heapq as hp

def find_smallest_elements(values, k):
    smallest_elements = hp.nsmallest(k, values)
    return smallest_elements
