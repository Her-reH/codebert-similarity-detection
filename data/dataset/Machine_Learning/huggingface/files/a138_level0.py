def modified_run_length_encoding(lst):
    """
    This function performs a modified run-length encoding on a list.
    
    Parameters:
    lst (list): The input list containing elements to encode.
    
    Returns:
    list: A list containing the run-length encoded elements.
    """
    # Check for empty list
    if not lst:
        return []
    
    # Initialize variables
    encoded_list = []  # This will hold the encoded results
    current_element = lst[0]  # First element to start counting
    count = 1  # Start counting occurrences

    # Loop through the list starting from the second element
    for i in range(1, len(lst)):
        if lst[i] == current_element:
            # If the same as current, increment count
            count += 1
        else:
            # If different, append the count and current element to the result
            encoded_list.append(count)
            encoded_list.append(current_element)
            # Update to the new element and reset count
            current_element = lst[i]
            count = 1
            
    # Don't forget to add the last counted element
    encoded_list.append(count)
    encoded_list.append(current_element)

    return encoded_list

def main():
    # Example usage
    sample_list = ['a', 'a', 'b', 'c', 'c', 'c', 'a']
    encoded_result = modified_run_length_encoding(sample_list)
    print("Original list:", sample_list)
    print("Encoded list:", encoded_result)

if __name__ == "__main__":
    main()
