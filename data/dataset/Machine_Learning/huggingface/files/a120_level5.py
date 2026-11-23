def sum_nested_list(elements):
    if not elements:
        return 0
    first = elements[0]
    rest = elements[1:]
    if isinstance(first, list):
        return sum_nested_list(first) + sum_nested_list(rest)
    else:
        return first + sum_nested_list(rest)
