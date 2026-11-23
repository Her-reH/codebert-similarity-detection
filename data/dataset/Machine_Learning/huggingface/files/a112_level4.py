def extract_symmetric(test_list):
    # Create a set of symmetric pairs
    symmetric_pairs = {(b, a) for a, b in test_list}
    
    # Find the intersection of the original list and symmetric pairs
    common_pairs = set(test_list) & symmetric_pairs
    
    # Filter pairs where the first element is less than the second
    result = {(a, b) for a, b in common_pairs if a < b}
    
    return result
