def calculate_product(values):
    product = 1
    for item in values:
        product *= item
    return product

def compute_k_product(data_list, index):
    result = calculate_product([row[index] for row in data_list])
    return result
