def extract_matching_elements(list1, list2, list3):
    matching_elements = []
    index = 0
    while index < len(list1):
        if list1[index] == list2[index] == list3[index]:
            matching_elements.append(list1[index])
        index += 1
    return matching_elements
