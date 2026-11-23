from collections import defaultdict

def find_most_frequent(numbers):
    frequency_map = defaultdict(int)
    for num in numbers:
        frequency_map[num] += 1
    most_frequent = max(frequency_map.items(), key=lambda pair: pair[1])
    return most_frequent
