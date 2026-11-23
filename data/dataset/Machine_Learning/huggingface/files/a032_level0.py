def is_odd(number):
    """
    Check if the given number is odd using a bitwise operator.

    Parameters:
    number (int): The number to be checked.

    Returns:
    bool: True if the number is odd, False otherwise.
    """
    # Using the bitwise AND operator to check if the least significant bit is 1
    return (number & 1) == 1

def main():
    # Test cases to demonstrate the function
    test_numbers = [0, 1, 2, 3, 4, 5, 10, 15, -1, -2]
    
    for num in test_numbers:
        if is_odd(num):
            print(f"{num} is odd.")
        else:
            print(f"{num} is even.")

if __name__ == "__main__":
    main()
