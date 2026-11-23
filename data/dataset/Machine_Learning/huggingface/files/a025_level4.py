def remove_matching_tuple(test_list1, test_list2):
    filtered_list = []
    for sub in test_list1:
        if sub not in test_list2:
            filtered_list.append(sub)
    return filtered_list
