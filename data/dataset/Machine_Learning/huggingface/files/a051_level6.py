def toggle_middle_bits(n):
    """
    Toggles the middle bits of the number n.
    :param n: The input number
    :return: The number with middle bits toggled
    """
    if n == 1:
        return 1
    
    # Calculate the highest power of 2 less than or equal to n
    highest_power = 1
    while highest_power <= n:
        highest_power <<= 1
    highest_power >>= 1
    
    # Create a mask to toggle the middle bits
    mask = highest_power - 1
    mask >>= 1
    
    # Toggle the middle bits using XOR
    return n ^ mask
