def remove_column(list1, n):
    # Iterate through each sublist in the main list
    for i in list1:
        # Remove the nth element from the current sublist
        del i[n]
    # Return the modified list
    return list1
