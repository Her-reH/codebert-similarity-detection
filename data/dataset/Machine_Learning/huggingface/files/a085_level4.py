def remove_column(list1, n):
    # Return the modified list after removing the nth column
    modified_list = list1
    # Iterate through each sublist in the modified list
    for sublist in modified_list:
        # Remove the nth element from the sublist
        del sublist[n]
    return modified_list
