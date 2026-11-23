def create_tuple_from_string_and_list(input_string: str, input_list: list) -> tuple:
    """
    Creates a new tuple by combining elements from a string and a list.

    Parameters:
    input_string (str): The input string to be converted into a tuple.
    input_list (list): The input list to be converted into a tuple.

    Returns:
    tuple: A new tuple containing elements from the string and the list.
    """
    # Convert the string into a tuple of characters
    string_tuple = tuple(input_string)
    
    # Convert the list into a tuple
    list_tuple = tuple(input_list)
    
    # Combine the two tuples into a single tuple
    combined_tuple = string_tuple + list_tuple
    
    return combined_tuple

# Example usage
if __name__ == "__main__":
    # Test cases
    test_string = "hello"
    test_list = [1, 2, 3, 4]
    
    # Call the function
    result = create_tuple_from_string_and_list(test_string, test_list)
    
    # Print the result
    print(f"Input String: {test_string}")
    print(f"Input List: {test_list}")
    print(f"Combined Tuple: {result}")
