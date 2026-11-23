def extract_even_numbers(numbers):
    """
    Extract even numbers from a list using list comprehension.
    :param numbers: List of integers
    :return: List of even integers
    """
    return [num for num in numbers if num % 2 == 0]
