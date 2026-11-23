def check_even_product(array, size):
    i = 0
    while i < size:
        if array[i] % 2 == 0:
            return True
        i += 1
    return False
