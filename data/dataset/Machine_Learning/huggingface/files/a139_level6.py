def count_unique_sublists(input_list):
    """
    Count the occurrences of unique sublists in a given list.
    :param input_list: A list of sublists
    :return: A dictionary with unique sublists as keys and their counts as values
    """
    from collections import defaultdict

    count_dict = defaultdict(int)
    for sublist in input_list:
        count_dict[tuple(sublist)] += 1
    return dict(count_dict)
