import math

def is_polite(number):
    """
    Calculate the nth polite number using a different mathematical approach.
    :param number: The position of the polite number to calculate
    :return: The nth polite number
    """
    adjusted_num = number + 1
    log_value = math.log(adjusted_num, 2)
    combined_log = math.log(adjusted_num + log_value, 2)
    return int(adjusted_num + combined_log)
