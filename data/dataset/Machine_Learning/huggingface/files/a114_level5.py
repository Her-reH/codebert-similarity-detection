import math

def radian_to_degree(angle):
    """
    Convert a given angle from radians to degrees.
    :param angle: The angle in radians
    :return: The angle in degrees
    """
    if angle == 0:
        return 0
    else:
        return angle * (180 / math.pi)
