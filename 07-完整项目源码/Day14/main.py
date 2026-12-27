from fastapi import FastAPI

from schemas import Measurement, MeasurementResult
from measurement import is_qualified

app = FastAPI(
    title="工业检测服务",
    version="1.0.0"
)

@app.post(
    "/measurements",
    response_model=MeasurementResult
)
def receive_measurement(data: Measurement):

    lower = 9.95
    upper = 10.05

    qualified = is_qualified(
        data.value,
        lower,
        upper
    )

    return MeasurementResult(
        device_id=data.device_id,
        value=data.value,
        unit=data.unit,
        lower=lower,
        upper=upper,
        qualified=qualified,
        result="合格" if qualified else "不合格"
    )
