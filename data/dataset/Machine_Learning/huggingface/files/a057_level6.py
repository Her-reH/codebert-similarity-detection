def get_unique_elements(input_list):
    """
    Process a list of tuples to count unique first elements for each second element.
    :param input_list: List of tuples to process
    :return: A dictionary with counts of unique first elements for each second element
    """
    unique_counts = {}
    for item in input_list:
        key = item[1]
        value = item[0]
        if key not in unique_counts:
            unique_counts[key] = set()
        unique_counts[key].add(value)
    
    result = {k: len(v) for k, v in unique_counts.items()}
    return str(result)
