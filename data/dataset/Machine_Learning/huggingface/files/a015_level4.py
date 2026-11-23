import sys

def tuple_size(tuple_list):
    # Calculate and return the size of the tuple in memory
    size = sys.getsizeof(tuple_list)
    return size
