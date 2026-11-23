def geometric_series_sum(first_term, num_terms, common_ratio):
    """
    Calculate the sum of a geometric series using a loop instead of the formula.
    :param first_term: The first term of the series
    :param num_terms: The number of terms in the series
    :param common_ratio: The common ratio between terms
    :return: The sum of the geometric series
    """
    if common_ratio == 1:
        return first_term * num_terms
    series_sum = 0
    for i in range(num_terms):
        series_sum += first_term * (common_ratio ** i)
    return series_sum
