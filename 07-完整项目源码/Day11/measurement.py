import math

def is_qualified(
    value: float,
    lower: float,
    upper: float
) -> bool:
    """判断检测值是否在允许范围内。"""

    if not all(
        math.isfinite(x)
        for x in (value, lower, upper)
    ):
        raise ValueError("检测参数必须为有限数值")

    if lower > upper:
        raise ValueError("下限不能大于上限")

    return lower <= value <= upper
