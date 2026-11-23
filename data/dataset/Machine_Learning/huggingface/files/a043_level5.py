def remove_duplicate_rows(test_list):
    unique_rows = []
    for sub in test_list:
        sorted_unique_sub = tuple(sorted(set(sub)))
        if sorted_unique_sub not in unique_rows:
            unique_rows.append(sorted_unique_sub)
    return set(unique_rows)
