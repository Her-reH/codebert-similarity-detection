def recursive_list_sum(data_list):
    total = 0
    for element in data_list:
        if type(element) == type([]):
            total += recursive_list_sum(element)
        else:
            total += element
    return total
