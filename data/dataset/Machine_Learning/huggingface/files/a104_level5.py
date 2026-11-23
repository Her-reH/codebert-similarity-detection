import heapq as hq

def heap_replace(heap, element):
    hq.heapify(heap)
    smallest = hq.heappop(heap)  # Remove the smallest element
    hq.heappush(heap, element)   # Push the new element
    return heap
