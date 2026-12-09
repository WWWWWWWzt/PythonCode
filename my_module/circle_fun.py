def circle_area(r: float) -> float:
    """
    该函数是用来计算元的面积以及周长（保留一位小数）
    返回两个值,1为面积2为周长
    """
    return 3.14 * r**2


def circle_len(r: float) -> float:
    """
    该函数是用来计算元的面积以及周长（保留一位小数）
    返回两个值,1为面积2为周长
    """
    return round(2 * 3.14 * r, 1)
