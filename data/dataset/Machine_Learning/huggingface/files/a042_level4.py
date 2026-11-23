def slope(point1_x, point1_y, point2_x, point2_y):
    # Calculate the difference in y-coordinates
    delta_y = point2_y - point1_y
    # Calculate the difference in x-coordinates
    delta_x = point2_x - point1_x
    # Compute and return the slope
    return float(delta_y) / delta_x
