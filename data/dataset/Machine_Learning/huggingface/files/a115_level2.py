def identify_differences(tuple1, tuple2):
    dissimilar_elements = tuple(set(tuple1) ^ set(tuple2))
    return dissimilar_elements
