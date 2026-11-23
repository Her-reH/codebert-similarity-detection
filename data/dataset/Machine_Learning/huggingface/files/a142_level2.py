def calculate_duplicate_sum(elements, size):
    return sum([item for item in elements if elements.count(item) > 1])
