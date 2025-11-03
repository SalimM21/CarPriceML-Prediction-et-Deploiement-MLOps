
from fastapi import FastAPI
from app.routes import health, predict

app = FastAPI(title="CarPriceML API")

app.include_router(health.router, prefix='')
app.include_router(predict.router, prefix='')
