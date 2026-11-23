def calculate_max_volume(total_sum):
    """
    Calculate the maximum volume by iterating through possible combinations of three numbers.
    :param total_sum: The total sum to be divided into three numbers
    :return: The maximum volume (product of the three numbers)
    """
    max_volume = 0
    for a in range(1, total_sum):
        for b in range(1, total_sum - a):
            c = total_sum - a - b
            current_volume = a * b * c
            if current_volume > max_volume:
                max_volume = current_volume
    return max_volume
