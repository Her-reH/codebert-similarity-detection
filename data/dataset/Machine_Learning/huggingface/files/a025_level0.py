def remove_matching_tuples(tuple1, tuple2):
    """
    Removes matching tuples from the given two tuples.

    Parameters:
    tuple1 (tuple): The first tuple.
    tuple2 (tuple): The second tuple.

    Returns:
    tuple: A new tuple containing elements from tuple1 that are not in tuple2.
    """
    # Convert tuple2 to a set for O(1) lookup time
    tuple2_set = set(tuple2)
    
    # Use a generator expression to filter out elements in tuple1 that are in tuple2
    result = tuple(element for element in tuple1 if element not in tuple2_set)
    
    return result

# Example usage
if __name__ == "__main__":
    # Test cases
    tuple1 = (1, 2, 3, 4, 5)
    tuple2 = (3, 4, 6, 7)
    print(f"Tuple1: {tuple1}")
    print(f"Tuple2: {tuple2}")
    print(f"Result after removing matching tuples: {remove_matching_tuples(tuple1, tuple2)}")
    print("---")

    tuple3 = ("apple", "banana", "cherry")
    tuple4 = ("banana", "orange")
    print(f"Tuple3: {tuple3}")
    print(f"Tuple4: {tuple4}")
    print(f"Result after removing matching tuples: {remove_matching_tuples(tuple3, tuple4)}")
    print("---")

    tuple5 = (10, 20, 30)
    tuple6 = (40, 50)
    print(f"Tuple5: {tuple5}")
    print(f"Tuple6: {tuple6}")
    print(f"Result after removing matching tuples: {remove_matching_tuples(tuple5, tuple6)}")
    print("---")

    tuple7 = ()
    tuple8 = (1, 2, 3)
    print(f"Tuple7: {tuple7}")
    print(f"Tuple8: {tuple8}")
    print(f"Result after removing matching tuples: {remove_matching_tuples(tuple7, tuple8)}")
