def aggregate_key_value(pairs):
    output = {}
    for key, value in pairs:
        output.setdefault(key, []).append(value)
    return output
