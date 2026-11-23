def decimal_to_binary(n):
    # Converts a decimal number to its binary representation
    # n: the decimal number to convert
    # Returns: binary string without the '0b' prefix
    return bin(n).replace("0b", "")
