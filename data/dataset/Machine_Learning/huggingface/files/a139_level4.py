def unique_sublists(list1):
    result = {}
    
    # First, count occurrences of each sublist
    for sublist in list1:
        key = tuple(sublist)
        if key not in result:
            result[key] = []
        result[key].append(1)
    
    # Then, sum the counts for each sublist
    for key, counts in result.items():
        result[key] = sum(counts)
    
    return result
