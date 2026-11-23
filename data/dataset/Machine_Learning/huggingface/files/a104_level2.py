import heapq as hp

def replace_heap(priority_queue, value):
    hp.heapify(priority_queue)
    hp.heapreplace(priority_queue, value)
    return priority_queue
