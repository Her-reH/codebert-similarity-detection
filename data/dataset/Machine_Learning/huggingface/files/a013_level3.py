def count_digs(tup):
    # Calculate the total number of digits in all elements of the tuple
    return sum([len(str(ele)) for ele in tup])

def sort_list(test_list):
    # Sort the list based on the total number of digits in each tuple
    test_list.sort(key=count_digs)
    # Return the sorted list as a string
    return str(test_list)
