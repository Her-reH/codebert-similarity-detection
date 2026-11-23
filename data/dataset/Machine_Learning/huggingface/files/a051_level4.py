def set_middle_bits(n):
    n = n | (n >> 16)
    n = n | (n >> 8)
    n = n | (n >> 4)
    n = n | (n >> 2)
    n = n | (n >> 1)
    return (n >> 1) ^ 1

def toggle_middle_bits(n):
    if n == 1:
        return 1
    return n ^ set_middle_bits(n)
