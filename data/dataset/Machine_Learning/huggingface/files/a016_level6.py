from collections import Counter

def find_max_frequency(numbers):
    """
    Find the number with the highest frequency in a list.
    :param numbers: List of integers
    :return: Tuple of the number and its frequency
    """
    frequency_map = Counter(numbers)
    max_num = max(frequency_map, key=frequency_map.get)
    return max_num, frequency_map[max_num]
