def is_qualified(
    value: float,
    lower: float,
    upper: float
) -> bool:
    """判断检测值是否在合格范围内。"""

    if lower > upper:
        raise ValueError("下限不能大于上限")

    return lower <= value <= upper
