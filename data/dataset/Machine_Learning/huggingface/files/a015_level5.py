import sys

def tuple_size(tuple_list):
    if isinstance(tuple_list, tuple):  # Added a conditional check
        return sys.getsizeof(tuple_list)
    else:
        raise TypeError("Input must be a tuple")  # Added error handling
