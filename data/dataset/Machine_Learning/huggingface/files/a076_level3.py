def get_product(val):
    # Initialize the result to 1
    res = 1
    # Multiply each element in the list
    for ele in val:
        res *= ele
    # Return the final product
    return res

def find_k_product(test_list, K):
    # Calculate the product of the K-th element in each sublist
    res = get_product([sub[K] for sub in test_list])
    # Return the computed product
    return res
