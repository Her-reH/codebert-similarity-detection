def find_dissimilar(tuple1, tuple2):
    dissimilar = []
    for item in tuple1:
        if item not in tuple2:
            dissimilar.append(item)
    for item in tuple2:
        if item not in tuple1:
            dissimilar.append(item)
    return tuple(dissimilar)
