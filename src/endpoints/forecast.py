import re
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from controllers.bmkg import CuacaBMKG

router = APIRouter()


class Payload(BaseModel):
    latitude: str
    longitude: str


@router.post("/forecast")
async def forecast(item: Payload):
    latitude = item.latitude
    longitude = item.longitude
    try:
        cuaca_bmkg = CuacaBMKG()
        data = cuaca_bmkg.start(lat=latitude, lon=longitude)
        if data:
            return JSONResponse(
                content={"data": data, "message": "success", "status": 200},
                status_code=200,
            )
        else:
            return JSONResponse(
                content={"data": data, "message": "Data Not Found", "status": 404},
                status_code=404,
            )
    except Exception as e:
        if re.search("status code", str(e)):
            pattern = r"status code (\d+) : (.+)"
            match = re.search(pattern, str(e))
            if match:
                status_code = int(match.group(1))
                message = match.group(2)
                raise HTTPException(status_code=status_code, detail=message)
            else:
                raise HTTPException(status_code=500, detail=str(e))
        else:
            raise HTTPException(status_code=500, detail=str(e))