from typing import Literal

from pydantic import BaseModel, Field

class Measurement(BaseModel):
    """检测请求模型。"""

    device_id: str = Field(
        min_length=1,
        max_length=20
    )

    value: float = Field(
        ge=0,
        le=100,
        allow_inf_nan=False
    )

    unit: Literal["mm"] = "mm"

class MeasurementResult(BaseModel):
    """检测响应模型。"""

    device_id: str
    value: float
    unit: str
    lower: float
    upper: float
    qualified: bool
    result: str
