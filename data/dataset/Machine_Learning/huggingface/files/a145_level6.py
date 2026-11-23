def octal_to_decimal(octal_num):
    """
    Convert an octal number to its decimal equivalent using a recursive approach.
    :param octal_num: The octal number to convert
    :return: The decimal equivalent of the octal number
    """
    if octal_num == 0:
        return 0
    else:
        return (octal_num % 10) + 8 * octal_to_decimal(octal_num // 10)
