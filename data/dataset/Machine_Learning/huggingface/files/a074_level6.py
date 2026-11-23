def flatten_list(nested_list):
    """
    Flatten a nested list using recursion.
    :param nested_list: The nested list to flatten
    :return: A flattened list
    """
    flat_list = []
    def recursive_flatten(sub_list):
        for item in sub_list:
            if isinstance(item, list):
                recursive_flatten(item)
            else:
                flat_list.append(item)
    recursive_flatten(nested_list)
    return flat_list
