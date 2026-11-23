def extract_even_numbers(input_list):
    """
    Extracts even numbers from a given list using list comprehension.
    :param input_list: The list to extract even numbers from
    :return: A list containing only the even numbers
    """
    return [num for num in input_list if num % 2 == 0]
