def recursive_list_sum(data_list):
    # Initialize the sum to zero
    total = 0
    # Iterate through each element in the list
    for element in data_list:
        # Check if the element is a nested list
        if type(element) == type([]):
            # Recursively calculate the sum of the nested list
            total = total + recursive_list_sum(element)
        else:
            # Add the element to the total sum
            total = total + element
    # Return the final sum
    return total
