def make_sum_even(arr):
    """
    Function to determine the minimum number to add to an array
    such that the sum of the array becomes even.

    Parameters:
    arr (list): A list of integers.

    Returns:
    int: The minimum number to add (0 if the sum is already even,
         1 if the sum is odd).
    """
    # Calculate the sum of the array
    total_sum = sum(arr)

    # Check if the sum is even
    if total_sum % 2 == 0:
        # If even, return 0 as we don't need to add anything
        return 0
    else:
        # If odd, return 1 to make the sum even
        return 1

def main():
    # Test the function with an example array
    example_array = [1, 2, 3, 4]  # Sum is 10 (even)
    print(f"Minimum number to add for array {example_array} is: {make_sum_even(example_array)}")

    example_array_odd = [1, 2, 3]  # Sum is 6 (odd)
    print(f"Minimum number to add for array {example_array_odd} is: {make_sum_even(example_array_odd)}")

if __name__ == "__main__":
    main()
