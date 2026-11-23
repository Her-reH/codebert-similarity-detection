def remove_duplicates(input_tuple):
    unique_set = set()
    result = tuple(element if element not in unique_set and not unique_set.add(element) 
                   else 'MSP' for element in input_tuple)
    return result
