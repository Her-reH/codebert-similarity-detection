def divide_even_odd(numbers):
    """
    Divide the first even number by the first odd number in the list.
    :param numbers: List of integers
    :return: Result of division or -1 if no even or odd number is found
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
    return even_num / odd_num if odd_num != 0 else -1
