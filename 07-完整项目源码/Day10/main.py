from fastapi import FastAPI
from pydantic import BaseModel, Field

# 创建 FastAPI 应用
app = FastAPI(title="工业检测数据校验接口")

# 定义检测数据模型
class Measurement(BaseModel):

    device_id: str = Field(
        min_length=1,
        max_length=20,
        description="设备编号"
    )

    value: float = Field(
        ge=0,
        le=100,
        allow_inf_nan=False,
        description="检测值，单位为毫米"
    )

    unit: str = Field(
        default="mm",
        pattern=r"^mm$",
        description="检测单位"
    )

# 接收检测数据
@app.post("/measurements")
def receive_measurement(data: Measurement):

    return {
        "message": "数据校验通过",
        "data": data.model_dump()
    }
