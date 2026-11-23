from itertools import combinations

def find_combinations(test_list):
    # Initialize an empty list to store the results
    result = []
    
    # Generate all possible pairs of tuples from the input list
    pairs = combinations(test_list, 2)
    
    # Iterate through each pair and compute the combined values
    for (a1, a2), (b1, b2) in pairs:
        combined = (b1 + a1, b2 + a2)
        result.append(combined)
    
    # Return the final list of combined tuples
    return result
