def find_even_numbers(mixed_list):
    """
    This function takes a mixed list of integers and other data types,
    and returns a list of even integers found in the input list.

    Parameters:
    mixed_list (list): A list containing a mix of integers and other data types.

    Returns:
    list: A list of even integers.
    """
    # Initialize an empty list to store even numbers
    even_numbers = []
    
    # Iterate through each element in the mixed list
    for element in mixed_list:
        # Check if the element is an integer
        if isinstance(element, int):
            # Check if the integer is even
            if element % 2 == 0:
                # Append the even number to the even_numbers list
                even_numbers.append(element)
    
    return even_numbers

def main():
    # Example mixed list containing integers, strings, and floats
    mixed_list = [1, 'hello', 2.5, 4, 'world', 6, 3, 8, True, None, -2]
    
    # Call the function and store the result
    even_numbers = find_even_numbers(mixed_list)
    
    # Print the result
    print("Even numbers in the mixed list:", even_numbers)

if __name__ == "__main__":
    main()
