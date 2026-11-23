def generate_pairs(input_list):
    pairs = []
    for index in range(len(input_list) - 1):
        first_element, second_element = input_list[index], input_list[index + 1]
        pair = (first_element, second_element)
        pairs.append(pair)
    return pairs
