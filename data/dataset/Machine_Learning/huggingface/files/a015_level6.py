import sys

def calculate_memory_usage(data_structure):
    """
    Calculate the memory usage of a data structure by summing the sizes of its elements.
    :param data_structure: The data structure (e.g., tuple) to calculate the size for
    :return: The total memory size of the data structure in bytes
    """
    if isinstance(data_structure, tuple):
        if not data_structure:  # Handle empty tuple
            return sys.getsizeof(data_structure)
        total_size = sys.getsizeof(data_structure)  # Base size of the tuple
        for element in data_structure:
            total_size += sys.getsizeof(element)  # Add size of each element
        return total_size
    else:
        raise TypeError("Input must be a tuple")
