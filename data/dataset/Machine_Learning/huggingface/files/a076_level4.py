def get_product(val):
    res = 1
    for ele in val:
        res *= ele
    return res

def find_k_product(test_list, K):
    # Extract the K-th element from each sublist
    k_elements = [sub[K] for sub in test_list]
    # Calculate the product of the extracted elements
    res = get_product(k_elements)
    return res
