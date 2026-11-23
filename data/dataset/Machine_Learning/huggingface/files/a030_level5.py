def index_minimum(test_list):
    min_index = 0
    min_value = test_list[0][1]
    for i, (_, value) in enumerate(test_list):
        if value < min_value:
            min_index = i
            min_value = value
    return test_list[min_index][0]
