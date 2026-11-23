def remove_replica(test_tup):
    # Create an empty set to track seen elements
    temp = set()
    # Generate a tuple where duplicates are replaced with 'MSP'
    res = tuple(ele if ele not in temp and not temp.add(ele) 
                else 'MSP' for ele in test_tup)
    # Return the resulting tuple
    return (res)
