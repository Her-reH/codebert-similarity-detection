def count_digits(tuple_data):
    return sum([len(str(element)) for element in tuple_data])

def sort_elements(input_list):
    input_list.sort(key=count_digits)
    return str(input_list)
