def remove_similar_row(test_list):
    # Step 1: Sort and convert each sublist to a tuple of unique elements
    processed_sublists = [tuple(sorted(set(sub))) for sub in test_list]
    
    # Step 2: Sort the list of tuples
    sorted_sublists = sorted(processed_sublists)
    
    # Step 3: Convert the sorted list of tuples to a set to remove duplicates
    unique_sublists = set(sorted_sublists)
    
    # Step 4: Return the final result
    return unique_sublists
