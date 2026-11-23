def calculate_duplicate_sum(elements, size):
    total = 0
    for element in elements:
        if elements.count(element) > 1:
            total += element
    return total
