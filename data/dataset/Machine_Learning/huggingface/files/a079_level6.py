def create_tuple(elements, new_element):
    """
    Creates a tuple by combining a list of elements with a new element.
    :param elements: List of elements
    :param new_element: New element to add
    :return: Tuple containing all elements and the new element
    """
    combined = list(elements)  # Convert the list to a new list
    combined.append(new_element)  # Add the new element
    return tuple(combined)  # Convert the list to a tuple and return
