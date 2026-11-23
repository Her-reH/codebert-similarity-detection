import math

def geometric_series_sum(initial_term, num_terms, common_ratio):
    if common_ratio == 1:
        return initial_term * num_terms
    else:
        return initial_term * (math.pow(common_ratio, num_terms) - 1) / (common_ratio - 1)
