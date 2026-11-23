def count_unique_keys(data):
    """
    Count unique keys for each value present in the input tuple.
    
    Parameters:
    data (tuple): A tuple where each element is a key-value pair.
    
    Returns:
    dict: A dictionary where keys are unique values from the tuple
          and values are the count of unique keys associated with each value.
    """
    
    # Initialize an empty dictionary to hold counts of unique keys per value
    value_key_count = {}

    # Iterate through the tuple to count occurrences of each value
    for key, value in data:
        # Check if the value is already a key in the dictionary
        if value not in value_key_count:
            # If not, initialize a set to store unique keys for this value
            value_key_count[value] = set()
        
        # Add the key to the set for the corresponding value
        value_key_count[value].add(key)

    # Transform the sets into counts of unique keys for each value
    for value in value_key_count:
        value_key_count[value] = len(value_key_count[value])

    return value_key_count


def main():
    # Example input: a tuple of key-value pairs
    data = (
        ('a', 1),
        ('b', 2),
        ('c', 1),
        ('d', 3),
        ('e', 2),
        ('f', 1)
    )

    # Call the function and print the result
    result = count_unique_keys(data)
    print(result)


if __name__ == "__main__":
    main()
