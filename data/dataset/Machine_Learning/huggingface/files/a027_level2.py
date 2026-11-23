def max_product_of_neighbors(number_list):
    return max(x * y for x, y in zip(number_list, number_list[1:]))
