def add_string(list, string):
    # Create a new list by formatting the string with each element in the list
    formatted_list = []
    for item in list:
        formatted_list.append(string.format(item))
    return formatted_list
