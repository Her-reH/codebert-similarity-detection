def append_string_to_elements(elements, text):
    """
    Appends a formatted string to each element in the list.
    :param elements: List of elements to format
    :param text: String template to format with each element
    :return: List of formatted strings
    """
    formatted_list = []
    for item in elements:
        formatted_list.append(text.format(item))
    return formatted_list
