def average_of_cubes(n):
    """
    Calculate the average of cubes of the first n natural numbers.
    
    :param n: The number of natural numbers to consider (must be a positive integer).
    :return: The average of the cubes of the first n natural numbers or 0 if n <= 0.
    """
    
    # Handle edge case for non-positive integers
    if n <= 0:
        return 0  # or raise ValueError("n must be a positive integer.")
    
    total_cubes = 0  # Initialize a variable to hold the sum of cubes
    
    # Calculate the sum of cubes of the first n natural numbers
    for i in range(1, n + 1):
        total_cubes += i ** 3  # Cube the current number and add to the total
    
    # Calculate the average
    average = total_cubes / n  # We divide the sum by n to get the average
    
    return average  # Return the calculated average


def main():
    # Test the function with a sample value
    n = 5  # Change this value to test with different inputs
    result = average_of_cubes(n)
    print(f"The average of cubes of the first {n} natural numbers is: {result}")

    
if __name__ == "__main__":
    main()
