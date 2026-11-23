def extract_unique_elements(nested_list):
    unique_elements = []
    seen = set()
    for sublist in nested_list:
        for item in sublist:
            if item not in seen:
                seen.add(item)
                unique_elements.append(item)
    return unique_elements
