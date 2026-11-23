def eliminate_duplicate_rows(input_list):
    unique_rows = set(sorted([tuple(sorted(set(row))) for row in input_list]))
    return unique_rows
