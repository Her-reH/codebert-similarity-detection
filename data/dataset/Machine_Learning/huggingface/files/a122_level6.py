def find_max_number(arr, n):
    """
    Constructs the maximum number from the given array of digits.
    :param arr: List of digits
    :param n: Number of digits in the array
    :return: The maximum number formed from the digits
    """
    # Use a recursive approach to construct the maximum number
    def construct_max(digits):
        if not digits:
            return 0
        max_digit = max(digits)
        digits.remove(max_digit)
        return max_digit * (10 ** len(digits)) + construct_max(digits)
    
    return construct_max(arr.copy())
