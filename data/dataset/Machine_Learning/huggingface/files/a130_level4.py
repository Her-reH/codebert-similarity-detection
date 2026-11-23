def extract_index_list(l1, l2, l3):
    result = []
    zipped_lists = zip(l1, l2, l3)
    
    for m, n, o in zipped_lists:
        if m == n and n == o:
            result.append(m)
    
    return result
