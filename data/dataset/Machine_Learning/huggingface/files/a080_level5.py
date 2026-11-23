import heapq as hq

def find_smallest_elements(nums, n):
    heap = nums.copy()
    hq.heapify(heap)
    result = []
    for _ in range(n):
        if heap:
            result.append(hq.heappop(heap))
    return result
