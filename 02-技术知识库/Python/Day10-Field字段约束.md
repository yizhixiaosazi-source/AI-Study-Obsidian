---
date: 2026-12-23
day: 10
tags: [Python, Pydantic, Field]
---
# Field 字段约束
[[学习首页]] · [[Day09课程索引]] · [[Day10课程索引]] · [[Day10-Pydantic数据校验与Field约束]] · [[Day10-Field字段约束]] · [[Day10-数据校验与业务规则]] · [[Day10-面试题]]

`Field` 用于声明 Pydantic 模型字段的约束和元数据。C++ 写手工 if，Python 可声明范围让框架执行。

| 参数 | 效果 | 示例 |
|---|---|---|
| ge/le | 含边界 | 0≤value≤100 |
| gt/lt | 不含边界 | 0<value<100 |
| min_length/max_length | 字符串长度 | 1–20 |
| pattern | 模式匹配 | ^mm$ |
| strict | 约束输入类型转换 | 数字字符串拒绝 |
| allow_inf_nan | 是否允许非有限浮点数 | False |
| description | OpenAPI 说明，不参与校验 | 检测值 |

```python
from pydantic import BaseModel, Field
class Measurement(BaseModel):
    value: float = Field(ge=0, le=100, allow_inf_nan=False)
```

没有默认值就必填。字段默认值通常不会自动校验；需要时显式配置 validate_default。长度约束不能排除纯空格。简单规则优先 Field，自定义规则 field_validator，跨字段规则 model_validator。

练习：值 0 和 100 通过；-1 和 101 拒绝。参考 [官方 Fields](https://docs.pydantic.dev/latest/concepts/fields/)。
