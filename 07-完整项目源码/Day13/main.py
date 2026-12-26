from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

from measurement import is_qualified

app = FastAPI(title="工业检测判定服务")

class Measurement(BaseModel):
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

@app.post("/measurements")
def receive_measurement(data: Measurement):

    lower = 9.95
    upper = 10.05

    qualified = is_qualified(
        data.value,
        lower,
        upper
    )

    return {
        "device_id": data.device_id,
        "value": data.value,
        "unit": data.unit,
        "lower": lower,
        "upper": upper,
        "qualified": qualified,
        "result": "合格" if qualified else "不合格"
    }
