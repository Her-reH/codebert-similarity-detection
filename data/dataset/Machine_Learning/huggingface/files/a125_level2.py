def check_triangle_validity(side1, side2, side3):
    angle_sum = side1 + side2 + side3
    if angle_sum == 180:
        return True
    else:
        return False
