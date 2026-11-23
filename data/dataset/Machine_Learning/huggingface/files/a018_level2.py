def count_elements(numbers):
    element_count = 0
    for item in numbers:
        if isinstance(item, tuple):
            break
        element_count += 1
    return element_count
