def pairwise_addition(tuple1, tuple2):
    """
    This function takes two tuples as input and returns a new tuple containing 
    the pairwise addition of their elements. The function assumes both tuples 
    are of equal length.
    
    Parameters:
    tuple1 (tuple): The first tuple of numbers.
    tuple2 (tuple): The second tuple of numbers.
    
    Returns:
    tuple: A tuple containing the pairwise sums of the input tuples.
    
    Raises:
    ValueError: If the input tuples are not of the same length.
    """
    
    # Check if both tuples have the same length
    if len(tuple1) != len(tuple2):
        raise ValueError("Both tuples must be of the same length.")
    
    # Use a generator expression to calculate the pairwise sums
    result = tuple(a + b for a, b in zip(tuple1, tuple2))
    
    return result

def main():
    # Example tuples
    tuple1 = (1, 2, 3)
    tuple2 = (4, 5, 6)
    
    # Calculate the pairwise addition
    added_tuple = pairwise_addition(tuple1, tuple2)
    
    # Print the result
    print(f"Pairwise addition of {tuple1} and {tuple2} results in: {added_tuple}")

if __name__ == "__main__":
    main()
