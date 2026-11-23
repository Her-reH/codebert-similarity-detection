def is_product_even(numbers):
    """
    Check if the product of a list of numbers is even.

    Parameters:
    numbers (list): A list of integers.

    Returns:
    bool: True if the product is even, False otherwise.
    """
    # If the list is empty, we cannot determine the product, return False
    if not numbers:
        raise ValueError("The input list must contain at least one number.")

    # Initialize a variable to keep track of the product
    product = 1

    # Iterate through each number in the list
    for num in numbers:
        # Multiply the current number with the product
        product *= num
        
        # If at any point the product is even, we can return True
        if product % 2 == 0:
            return True

    # If the loop completes and the product is odd, return False
    return False


def main():
    # Example usage of the function
    numbers = [1, 3, 5]  # Example list with an odd product
    print(f"The product of {numbers} is even: {is_product_even(numbers)}")

    numbers = [1, 2, 3]  # Example list with an even product
    print(f"The product of {numbers} is even: {is_product_even(numbers)}")

    numbers = []  # Empty list example
    try:
        print(f"The product of {numbers} is even: {is_product_even(numbers)}")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
