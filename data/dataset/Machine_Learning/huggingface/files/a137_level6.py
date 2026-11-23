def find_previous_palindrome(n):
    """
    Find the largest palindrome smaller than the given number.
    :param n: The number to find the previous palindrome for
    :return: The largest palindrome smaller than n
    """
    def is_palindrome(x):
        return str(x) == str(x)[::-1]

    x = n - 1
    while x > 0:
        if is_palindrome(x):
            return x
        x -= 1
    return None
