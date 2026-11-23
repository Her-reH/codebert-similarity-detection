def calculate_cube_average(n):
    """
    Calculate the average of cubes of numbers from 1 to n using a mathematical formula.
    :param n: The upper limit of the range
    :return: The average of cubes, rounded to 6 decimal places
    """
    # Using the formula for the sum of cubes: (n(n + 1)/2)^2
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    average = sum_of_cubes / n
    return round(average, 6)
