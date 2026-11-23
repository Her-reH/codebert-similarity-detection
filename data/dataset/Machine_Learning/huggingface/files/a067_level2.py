import math

def geometric_series_sum(first_term, num_terms, common_ratio):
    series_sum = (first_term * (1 - math.pow(common_ratio, num_terms))) / (1 - common_ratio)
    return series_sum
