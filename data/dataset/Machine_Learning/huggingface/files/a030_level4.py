def index_minimum(test_list):
    # Extract the minimum value based on the second element in each tuple
    min_value = min(test_list, key=lambda x: x[1])
    # Return the first element of the tuple with the minimum value
    return min_value[0]
