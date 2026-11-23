def nth_power_of_elements(lst: list, n: int) -> list:
    """
    Calculate the n-th power of each element in a list using a lambda function.

    Parameters:
    lst (list): A list of numbers (integers or floats).
    n (int): The power to which each element will be raised.

    Returns:
    list: A new list containing the n-th power of each element.
    """
    # Use map() with a lambda function to apply the n-th power to each element
    result = list(map(lambda x: x ** n, lst))
    return result

# Example usage
if __name__ == "__main__":
    # Test cases
    test_list = [1, 2, 3, 4, 5]
    power = 3

    # Calculate the 3rd power of each element
    result = nth_power_of_elements(test_list, power)
    print(f"Original list: {test_list}")
    print(f"List after raising each element to the power of {power}: {result}")

    # Edge case: Empty list
    empty_list = []
    result_empty = nth_power_of_elements(empty_list, power)
    print(f"Original list: {empty_list}")
    print(f"List after raising each element to the power of {power}: {result_empty}")

    # Edge case: Negative power
    negative_power = -2
    result_negative = nth_power_of_elements(test_list, negative_power)
    print(f"Original list: {test_list}")
    print(f"List after raising each element to the power of {negative_power}: {result_negative}")
