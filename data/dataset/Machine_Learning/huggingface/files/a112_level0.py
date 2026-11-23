def extract_symmetric_pairs(tuples_list):
    """
    Extracts all symmetric pairs from a list of tuples.
    
    A symmetric pair (a, b) is one that has a corresponding pair (b, a) in the list.

    Parameters:
    tuples_list (list of tuple): A list containing tuples of integers.

    Returns:
    list of tuple: A list of unique symmetric pairs.
    """
    # Use a set to store tuples for quick look-up
    seen = set(tuples_list)
    symmetric_pairs = set()  # To store unique symmetric pairs

    # Iterate through the original list of tuples
    for a, b in tuples_list:
        # Check if the symmetric pair exists
        if (b, a) in seen:
            # Add the pair in sorted order to avoid duplicates
            symmetric_pairs.add(tuple(sorted((a, b))))

    # Convert the set to a list before returning
    return list(symmetric_pairs)


def main():
    # Example input
    tuples_list = [(1, 2), (2, 1), (3, 4), (5, 6), (4, 3), (7, 8)]
    # Extract symmetric pairs
    result = extract_symmetric_pairs(tuples_list)
    # Print the result
    print("Symmetric pairs:", result)

if __name__ == "__main__":
    main()
