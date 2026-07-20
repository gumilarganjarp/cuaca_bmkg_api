import argparse
import uvicorn
from fastapi import FastAPI
from endpoints.forecast import router as cuaca_bmkg

# Inisialisasi aplikasi FastAPI
app_forecast_bmkg = FastAPI(
    title="Cuaca BMKG",
    version="1.0",
    description="API Weather Forecast BMKG",
)

# Sertakan router
app_forecast_bmkg.include_router(cuaca_bmkg, prefix="/bmkg", tags=["BMKG"])


if __name__ == "__main__":
    argp = argparse.ArgumentParser(description="API")
    argp.add_argument(
        "-p", "--port", dest="port", help="engine port listened", type=int, default=8000
    )
    argp.add_argument("-apps", "--apps", dest="apps", help="apps listened")

    args = argp.parse_args()

    if args.apps == "forecast_bmkg":
        uvicorn.run(
            "api:app_forecast_bmkg",
            host="0.0.0.0",
            port=args.port,
            workers=5,
            # reload=True,
        )
