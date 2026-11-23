def check_Consecutive(l):
    sorted_list = sorted(l)
    min_val = min(l)
    max_val = max(l)
    expected_list = list(range(min_val, max_val + 1))
    return sorted_list == expected_list
