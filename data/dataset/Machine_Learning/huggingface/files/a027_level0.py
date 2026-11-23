def largest_adjacent_product(numbers):
    """Find the largest product of adjacent elements in a list of integers.
    
    Args:
        numbers (list): A list of integers.
        
    Returns:
        int: The largest product of adjacent elements, or None if the list has fewer than 2 elements.
    """
    
    # Check if the list has fewer than 2 elements
    if len(numbers) < 2:
        return None

    # Initialize the maximum product using the product of the first two elements
    max_product = numbers[0] * numbers[1]
    
    # Loop through the list starting from the second element to the second last
    for i in range(1, len(numbers) - 1):
        # Calculate the product of the current element and the next element
        product = numbers[i] * numbers[i + 1]
        
        # Update max_product if the current product is greater
        if product > max_product:
            max_product = product
            
    return max_product


def main():
    # Example list of integers
    numbers = [3, 6, -2, -5, 7, 3]
    
    # Call the function and print the result
    result = largest_adjacent_product(numbers)
    print(f"The largest product of adjacent elements is: {result}")


if __name__ == "__main__":
    main()
