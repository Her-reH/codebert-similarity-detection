def get_Nth_Digit(a, b, c):
    while (c > 0):
        c -= 1
        a *= 10
        result = a // b
        a %= b
    return result
