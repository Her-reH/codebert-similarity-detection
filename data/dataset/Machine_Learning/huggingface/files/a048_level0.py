from itertools import combinations

def find_combination_sums(tuples_list):
    """
    Find all combinations of sums with tuples in the given tuple list.

    Parameters:
    tuples_list (list of tuples): A list of tuples containing integers.

    Returns:
    list: A list of sums of all possible combinations of elements from the tuples.
    """
    # Step 1: Extract all elements from the tuples into a single list
    elements = []
    for tup in tuples_list:
        elements.extend(tup)

    # Step 2: Generate all possible combinations of the elements
    # We use combinations of length equal to the number of tuples
    num_tuples = len(tuples_list)
    if num_tuples == 0:
        return []  # Edge case: empty list

    # Step 3: Calculate the sum for each combination
    result = []
    for combo in combinations(elements, num_tuples):
        result.append(sum(combo))

    return result

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [(1, 2), (3, 4)],  # Normal case
        [(1,)],            # Single tuple
        [],                # Empty list
        [(1, 2, 3), (4, 5), (6,)],  # Tuples of varying lengths
        [(10,), (20,), (30,)]       # Single-element tuples
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print(f"Combination sums: {find_combination_sums(test)}")
        print("---")
