def divide_even_odd(numbers):
    """
    Find the first even and first odd number in the list and return their division.
    :param numbers: List of integers
    :return: Division of the first even by the first odd, or -1 if either is not found
    """
    even_num = -1
    odd_num = -1
    
    for num in numbers:
        if even_num == -1 and num % 2 == 0:
            even_num = num
        if odd_num == -1 and num % 2 != 0:
            odd_num = num
        if even_num != -1 and odd_num != -1:
            break
    
    if even_num == -1 or odd_num == -1:
        return -1
    return even_num / odd_num
