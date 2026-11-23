def count_odd_set_bits(number):
    if (number % 2 != 0):
        return (number + 1) // 2
    bit_count = bin(number).count('1')
    result = number // 2
    if (bit_count % 2 != 0):
        result += 1
    return result
