def count_odd_set_bits(num):
    """
    Count numbers with an odd number of set bits up to 'num'.
    :param num: The upper limit to check for odd set bits
    :return: The count of numbers with odd set bits
    """
    def is_odd_set_bits(x):
        # Count the number of set bits in x
        bits = 0
        while x > 0:
            bits += x & 1
            x >>= 1
        return bits % 2 != 0

    count = 0
    for i in range(1, num + 1):
        if is_odd_set_bits(i):
            count += 1
    return count
