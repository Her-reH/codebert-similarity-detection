def calculate_product(values):
    product = 1
    i = 0
    while i < len(values):
        product *= values[i]
        i += 1
    return product

def compute_k_product(test_list, K):
    k_elements = [row[K] for row in test_list]
    result = calculate_product(k_elements)
    return result
