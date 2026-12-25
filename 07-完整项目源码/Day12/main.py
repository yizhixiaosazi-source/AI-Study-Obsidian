from fastapi import FastAPI
from pydantic import BaseModel, Field

from measurement import is_qualified

app = FastAPI()

class Measurement(BaseModel):
    device_id: str = Field(min_length=1)

    value: float = Field(
        ge=0,
        le=100,
        allow_inf_nan=False
    )

@app.post("/measurements")
def receive_measurement(data: Measurement):

    qualified = is_qualified(
        data.value,
        9.95,
        10.05
    )

    return {
        "device_id": data.device_id,
        "value": data.value,
        "qualified": qualified
    }
