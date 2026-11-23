def remove_similar_rows(matrix):
    """
    Function to remove similar rows from a given tuple matrix.
    
    Args:
    matrix (tuple of tuples): The input matrix from which similar rows need to be removed.
    
    Returns:
    tuple: A new matrix (tuple of tuples) with similar rows removed.
    """
    # Initialize a set to keep track of unique rows
    unique_rows = set()
    
    # Initialize a list to store the result rows
    result_rows = []
    
    # Iterate through each row in the matrix
    for row in matrix:
        # Convert the row to a tuple (to ensure it's hashable for the set)
        row_tuple = tuple(row)
        
        # Check if the row is not already in the set of unique rows
        if row_tuple not in unique_rows:
            # Add the row to the set of unique rows
            unique_rows.add(row_tuple)
            # Append the row to the result list
            result_rows.append(row_tuple)
    
    # Convert the list of result rows back to a tuple
    return tuple(result_rows)

def main():
    # Example matrix with similar rows
    matrix = (
        (1, 2, 3),
        (4, 5, 6),
        (1, 2, 3),
        (7, 8, 9),
        (4, 5, 6),
        (10, 11, 12)
    )
    
    # Remove similar rows
    unique_matrix = remove_similar_rows(matrix)
    
    # Print the result
    print("Original matrix:")
    for row in matrix:
        print(row)
    
    print("\nMatrix after removing similar rows:")
    for row in unique_matrix:
        print(row)

if __name__ == "__main__":
    main()
