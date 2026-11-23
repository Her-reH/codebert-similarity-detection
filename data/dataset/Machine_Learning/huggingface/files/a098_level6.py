def hamming_distance(num1, num2):
    """
    Calculate the Hamming distance between two numbers.
    :param num1: First integer
    :param num2: Second integer
    :return: Hamming distance as an integer
    """
    # Convert numbers to binary strings of equal length
    bin1 = bin(num1)[2:]
    bin2 = bin(num2)[2:]
    max_len = max(len(bin1), len(bin2))
    bin1 = bin1.zfill(max_len)
    bin2 = bin2.zfill(max_len)
    
    # Count differing bits
    distance = 0
    for bit1, bit2 in zip(bin1, bin2):
        if bit1 != bit2:
            distance += 1
    return distance
