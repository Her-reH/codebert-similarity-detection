def set_middle_bits(n):
    # Perform bitwise OR operations to set middle bits
    n |= n >> 1
    n |= n >> 2
    n |= n >> 4
    n |= n >> 8
    n |= n >> 16
    # Return the result of XOR operation to isolate middle bits
    return (n >> 1) ^ 1

def toggle_middle_bits(n):
    # Handle the special case when n is 1
    if n == 1:
        return 1
    # Toggle the middle bits using the set_middle_bits function
    return n ^ set_middle_bits(n)
