def add_three_min_positives(numbers):
    return sum(sorted([num for num in numbers if num > 0])[:3])
