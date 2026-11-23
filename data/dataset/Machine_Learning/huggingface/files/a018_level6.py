def count_elements_before_tuple(sequence):
    """
    Count the number of elements in the sequence before encountering a tuple.
    :param sequence: The input sequence to process
    :return: The count of elements before the first tuple
    """
    return next((i for i, item in enumerate(sequence) if isinstance(item, tuple)), len(sequence))
