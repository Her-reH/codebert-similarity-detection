def convert_to_binary(decimal_num):
    """
    Convert a decimal number to binary using a custom algorithm.
    :param decimal_num: The decimal number to convert
    :return: The binary representation as a string
    """
    if decimal_num == 0:
        return "0"
    
    binary_str = ""
    while decimal_num > 0:
        binary_str = str(decimal_num % 2) + binary_str
        decimal_num = decimal_num // 2
    
    return binary_str
