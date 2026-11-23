def get_keys_as_list(dictionary: dict) -> list:
    """
    Returns the keys of a dictionary as a list.

    Parameters:
    dictionary (dict): The input dictionary.

    Returns:
    list: A list containing the keys of the dictionary.
    """
    # Handle edge case: if the input is not a dictionary
    if not isinstance(dictionary, dict):
        raise TypeError("Input must be a dictionary.")

    # Use the .keys() method to get the keys and convert it to a list
    return list(dictionary.keys())

# Example usage
if __name__ == "__main__":
    # Test cases
    test_dict = {"name": "Alice", "age": 25, "city": "New York"}
    empty_dict = {}
    non_dict_input = "This is not a dictionary"

    # Test 1: Normal dictionary
    print("Test 1 - Normal dictionary:")
    print(get_keys_as_list(test_dict))  # Output: ['name', 'age', 'city']

    # Test 2: Empty dictionary
    print("Test 2 - Empty dictionary:")
    print(get_keys_as_list(empty_dict))  # Output: []

    # Test 3: Non-dictionary input (error handling)
    print("Test 3 - Non-dictionary input:")
    try:
        print(get_keys_as_list(non_dict_input))
    except TypeError as e:
        print(f"Error: {e}")  # Output: Error: Input must be a dictionary.
