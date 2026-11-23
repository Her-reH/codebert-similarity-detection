def is_consecutive(sequence):
    """
    Check if the elements in the sequence are consecutive.
    :param sequence: The list of numbers to check
    :return: True if the sequence is consecutive, False otherwise
    """
    sorted_seq = sorted(sequence)
    for i in range(len(sorted_seq) - 1):
        if sorted_seq[i + 1] != sorted_seq[i] + 1:
            return False
    return True
