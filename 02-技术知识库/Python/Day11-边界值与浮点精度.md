---
date: 2026-12-24
day: 11
tags: [Python, Function, Testing, 工业检测, AI应用开发]
---
# 边界值与浮点精度
[[学习首页]] · [[Day10课程索引]] · [[Day11课程索引]] · [[Day11-Python函数封装与合格判定]] · [[Day11-Python函数与返回值]] · [[Day11-边界值与浮点精度]] · [[Day11-面试题]]

闭区间 [9.95,10.05] 包含两端；验证 9.94、9.95、10.00、10.05、10.06，且反向区间以及 NaN、正负无穷应抛出异常。

### 6.3 浮点数精度问题

Python 的 `float` 通常与 C++ 的 `double` 一样采用双精度二进制浮点数表示。

```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

预期输出：

```text
0.30000000000000004
False
```

精密检测场景需要格外注意这一点。

可以使用标准库中的 `Decimal` 进行十进制运算：

```python
from decimal import Decimal

value = Decimal("0.1") + Decimal("0.2")

print(value)
print(value == Decimal("0.3"))
```

输出：

```text
0.3
True
```

建议从原始十进制字符串构造 `Decimal`，而不是先转成浮点数再构造。

实际计量软件还需要遵循规定的测量精度、修约规则和测量不确定度要求，不能简单地通过增加一个任意误差值来放宽合格范围。


## 七、自动化测试（选学）

### test\_measurement.py

```python
import pytest

from measurement import is_qualified

@pytest.mark.parametrize(
    "value, expected",
    [
        (9.94, False),
        (9.95, True),
        (10.00, True),
        (10.05, True),
        (10.06, False)
    ]
)
def test_boundary(value, expected):

    assert is_qualified(
        value, 9.95, 10.05
    ) == expected

def test_invalid_limits():

    with pytest.raises(ValueError):
        is_qualified(10.00, 10.05, 9.95)

@pytest.mark.parametrize(
    "value",
    [
        float("nan"),
        float("inf"),
        float("-inf")
    ]
)
def test_non_finite(value):

    with pytest.raises(ValueError):
        is_qualified(value, 9.95, 10.05)
```

`requirements.txt`：

```text
pytest>=8,<10
```

安装并执行：

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

预期结果：

```text
9 passed
```

其中 `parametrize` 是参数化测试，可以使用同一个测试函数验证多组数据；`pytest.raises()` 用于验证指定异常是否被正确抛出。

补归档验证：main.py 输出符合预期；本环境未安装 pytest，直接调用同一函数，以原测试的 5 组边界、1 组反向区间和 3 组非有限值进行等价断言，9 组全部通过。未运行 pytest 命令。


