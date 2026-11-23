from collections import Counter

def calculate_frequency(input_list):
    frequency_result = [(*item, count) for item, count in Counter(input_list).items()]
    return str(frequency_result)
