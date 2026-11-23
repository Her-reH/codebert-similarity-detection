def count_odd_set_bits(num):
    if num % 2 == 1:
        return (num + 1) // 2
    bit_count = bin(num).count('1')
    result = num // 2
    if bit_count % 2 == 1:
        result += 1
    return result
