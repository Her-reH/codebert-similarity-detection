def arrange_nested_lists(nested_lists):
    nested_lists.sort()
    nested_lists.sort(key=len)
    return nested_lists
