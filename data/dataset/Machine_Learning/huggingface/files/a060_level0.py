def split_list_every_nth(lst: list, n: int) -> list[list]:
    """
    Splits a list into sublists for every nth element.

    Parameters:
    lst (list): The input list to be split.
    n (int): The interval at which to split the list.

    Returns:
    list[list]: A list of sublists, each containing n elements (or fewer for the last sublist).

    Raises:
    ValueError: If n is less than or equal to 0.
    """
    # Handle invalid input for n
    if n <= 0:
        raise ValueError("n must be a positive integer greater than 0.")

    # Use list comprehension to split the list into sublists of size n
    return [lst[i:i + n] for i in range(0, len(lst), n)]

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], 3),  # Normal case
        ([1, 2, 3, 4, 5], 2),              # Even split
        ([1, 2, 3, 4, 5], 5),              # Split into one sublist
        ([1, 2, 3, 4, 5], 10),             # n larger than list size
        ([], 3),                           # Empty list
    ]

    for lst, n in test_cases:
        try:
            result = split_list_every_nth(lst, n)
            print(f"Input: {lst}, n: {n}")
            print(f"Result: {result}")
            print("---")
        except ValueError as e:
            print(f"Input: {lst}, n: {n}")
            print(f"Error: {e}")
            print("---")
