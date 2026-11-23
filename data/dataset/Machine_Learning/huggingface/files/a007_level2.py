def select_students(candidates, height, weight):
    filtered = {key: value for key, value in candidates.items() if value[0] >= height and value[1] >= weight}
    return filtered
