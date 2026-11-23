from collections import defaultdict

def find_max_frequency(numbers):
    frequency_map = defaultdict(int)
    for num in numbers:
        frequency_map[num] += 1
    max_frequency = max(frequency_map.items(), key=lambda item: item[1])
    return max_frequency
