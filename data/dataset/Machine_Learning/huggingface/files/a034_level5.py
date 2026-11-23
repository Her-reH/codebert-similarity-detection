def calculate_remainder(array, length, divisor):
    product = 1
    i = 0
    while i < length:
        product = (product * (array[i] % divisor)) % divisor
        i += 1
    return product % divisor
