from fastapi import FastAPI
from api.endpoints import orders, discounts
from core.config import settings

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

app.include_router(orders.router, prefix="/api/v1", tags=["orders"])
app.include_router(discounts.router, prefix="/api/v1", tags=["discounts"])


@app.get("/")
async def root():
    return {"message": "Order Calculation System"}


# Автоматический сидинг при запуске
@app.on_event("startup")
async def startup_event():
    from seed import Seeder
    seeder = Seeder()
    seeder.run()
    print("Database seeded automatically on startup")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
