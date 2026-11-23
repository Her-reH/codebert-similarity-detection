def add_string(list, string):
    # Create a new list by formatting the string with each element in the input list
    add_string = [string.format(i) for i in list]
    # Return the newly created list
    return add_string
