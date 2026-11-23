def adjacent_num_product(list_nums):
    pairs = zip(list_nums, list_nums[1:])
    products = [a * b for a, b in pairs]
    return max(products)
