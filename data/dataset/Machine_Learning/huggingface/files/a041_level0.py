def is_distinct(t: tuple) -> bool:
    """
    Check if all elements in the given tuple are distinct (unique).

    Parameters:
    t (tuple): The tuple to check for distinct elements.

    Returns:
    bool: True if all elements are distinct, False otherwise.
    """
    # Edge case: If the tuple is empty, it is considered distinct
    if not t:
        return True

    # Use a set to check for duplicates
    # Sets automatically remove duplicates, so if the length of the set
    # is less than the length of the tuple, there are duplicates
    return len(t) == len(set(t))


# Test cases to verify the function
if __name__ == "__main__":
    # Test case 1: Tuple with distinct elements
    test1 = (1, 2, 3, 4)
    print(f"Test 1: {test1} -> {is_distinct(test1)}")  # Expected: True

    # Test case 2: Tuple with duplicate elements
    test2 = (1, 2, 2, 3)
    print(f"Test 2: {test2} -> {is_distinct(test2)}")  # Expected: False

    # Test case 3: Empty tuple
    test3 = ()
    print(f"Test 3: {test3} -> {is_distinct(test3)}")  # Expected: True

    # Test case 4: Tuple with a single element
    test4 = (42,)
    print(f"Test 4: {test4} -> {is_distinct(test4)}")  # Expected: True

    # Test case 5: Tuple with mixed data types
    test5 = (1, "apple", 3.14, True)
    print(f"Test 5: {test5} -> {is_distinct(test5)}")  # Expected: True

    # Test case 6: Tuple with duplicate mixed data types
    test6 = (1, "apple", 3.14, True, 1)
    print(f"Test 6: {test6} -> {is_distinct(test6)}")  # Expected: False
