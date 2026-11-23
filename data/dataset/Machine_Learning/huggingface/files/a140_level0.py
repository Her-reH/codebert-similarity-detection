def flatten_tuple_matrix(matrix):
    """
    Flattens a given tuple matrix into a list of tuples, 
    where each tuple represents a column of the original matrix.
    
    Parameters:
    matrix (tuple): A tuple of tuples, where each inner tuple represents a row.

    Returns:
    list: A list of tuples, where each tuple represents a column from the input matrix.
    """
    # Check if the matrix is empty
    if not matrix or not isinstance(matrix, tuple):
        return []

    # Determine the number of rows and columns
    num_rows = len(matrix)
    num_cols = len(matrix[0]) if num_rows > 0 else 0

    # Initialize a list to hold the tuples for each column
    column_list = []

    # Iterate over the columns
    for col in range(num_cols):
        # Create a tuple for the current column by accessing each row
        column_tuple = tuple(matrix[row][col] for row in range(num_rows))
        # Append the column tuple to the list
        column_list.append(column_tuple)

    return column_list

def main():
    # Example usage
    matrix = (
        (1, 2, 3),
        (4, 5, 6),
        (7, 8, 9)
    )
    
    result = flatten_tuple_matrix(matrix)
    print(result)  # Output: [(1, 4, 7), (2, 5, 8), (3, 6, 9)]
    
if __name__ == "__main__":
    main()
