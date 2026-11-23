def count_hex_digits(start, end):
    """
    Count the number of hexadecimal digits (A-F) in the range [start, end].
    :param start: The starting number of the range
    :param end: The ending number of the range
    :return: The count of hexadecimal digits in the range
    """
    def has_hex_digit(num):
        while num > 0:
            remainder = num % 16
            if remainder >= 10:
                return True
            num = num // 16
        return False

    hex_count = 0
    for num in range(start, end + 1):
        if 10 <= num <= 15:
            hex_count += 1
        elif num > 15 and has_hex_digit(num):
            hex_count += 1
    return hex_count
