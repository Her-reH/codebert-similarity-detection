from collections import defaultdict

def max_occurrences(nums):
    frequency_map = defaultdict(int)
    
    for number in nums:
        frequency_map[number] += 1
    
    max_item = max(frequency_map.items(), key=lambda pair: pair[1])
    
    return max_item
