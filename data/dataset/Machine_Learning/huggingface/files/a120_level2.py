def calculate_nested_sum(items):
    sum_total = 0
    for item in items:
        if isinstance(item, list):
            sum_total += calculate_nested_sum(item)
        else:
            sum_total += item
    return sum_total
