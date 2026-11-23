def verify_unique(input_tuple):
    is_unique = True
    seen_elements = set()
    for item in input_tuple:
        if item in seen_elements:
            is_unique = False
            break
        seen_elements.add(item)
    return is_unique
