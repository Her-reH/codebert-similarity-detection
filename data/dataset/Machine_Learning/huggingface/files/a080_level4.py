import heapq as hq

def heap_queue_smallest(nums, n):
    # Reordered the logic to first prepare the input and then compute the result
    result = hq.nsmallest(n, nums)
    return result
