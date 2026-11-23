def find_element(tuple_data, target):
    found = False
    for item in tuple_data:
        if item == target:
            found = True
            break
    return found
