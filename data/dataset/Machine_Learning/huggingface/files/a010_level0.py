def rearrange_tuples(tuples: list[tuple], order: list) -> list[tuple]:
    """
    Rearrange the given tuples based on the specified order.

    Parameters:
    tuples (list[tuple]): A list of tuples to be rearranged.
    order (list): A list specifying the desired order of the first elements of the tuples.

    Returns:
    list[tuple]: The rearranged list of tuples.
    """
    # Edge case: If tuples or order is empty, return an empty list
    if not tuples or not order:
        return []

    # Create a mapping from the first element of each tuple to the tuple itself
    tuple_map = {t[0]: t for t in tuples}

    # Reorder the tuples based on the order list
    rearranged = []
    for key in order:
        if key in tuple_map:  # Only add if the key exists in the mapping
            rearranged.append(tuple_map[key])

    # Handle tuples with elements not in the order list (optional)
    # Append them at the end if needed
    remaining = [t for t in tuples if t[0] not in order]
    rearranged.extend(remaining)

    return rearranged


# Example usage
if __name__ == "__main__":
    # Test case 1: Normal case
    tuples = [('a', 1), ('b', 2), ('c', 3)]
    order = ['b', 'a', 'c']
    print(rearrange_tuples(tuples, order))  # Output: [('b', 2), ('a', 1), ('c', 3)]

    # Test case 2: Order contains elements not in tuples
    tuples = [('a', 1), ('b', 2)]
    order = ['b', 'c', 'a']
    print(rearrange_tuples(tuples, order))  # Output: [('b', 2), ('a', 1)]

    # Test case 3: Tuples contain elements not in order
    tuples = [('a', 1), ('b', 2), ('d', 4)]
    order = ['b', 'a']
    print(rearrange_tuples(tuples, order))  # Output: [('b', 2), ('a', 1), ('d', 4)]

    # Test case 4: Empty tuples or order
    tuples = []
    order = ['a', 'b']
    print(rearrange_tuples(tuples, order))  # Output: []

    tuples = [('a', 1), ('b', 2)]
    order = []
    print(rearrange_tuples(tuples, order))  # Output: []
