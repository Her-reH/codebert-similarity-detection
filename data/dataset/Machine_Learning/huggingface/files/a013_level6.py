def calculate_digit_lengths(tuple_data):
    return sum(len(str(element)) for element in tuple_data)

def sort_by_digit_count(data_list):
    sorted_list = sorted(data_list, key=lambda x: sum(len(str(item)) for item in x))
    return str(sorted_list)
