from fastapi import FastAPI
from pydantic import BaseModel

# 创建 FastAPI 应用对象
app = FastAPI(title="工业检测数据接口")

# 定义请求体的数据结构
class Measurement(BaseModel):
    device_id: str
    value: float
    unit: str = "mm"

# 定义 POST 接口
@app.post("/measurements")
def receive_measurement(data: Measurement):
    return {
        "message": "检测数据接收成功",
        "data": data.model_dump()
    }
