import heapq as hq

def heap_queue_smallest(nums, n):
    # Retrieve the n smallest elements from the list using heapq
    smallest_nums = hq.nsmallest(n, nums)
    # Return the list of smallest elements
    return smallest_nums
