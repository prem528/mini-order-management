from fastapi import FastAPI
from .database import Base, engine
from .routes.auth_routes import router as auth_router
from .routes.orders_routes import router as orders_router
from . import jobs
import logging
import asyncio

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")
logger = logging.getLogger("app")

app = FastAPI(title="Mini Order Management API (FastAPI + MySQL)")

 
from .models.models import User, Order 
Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(orders_router)

@app.on_event("startup")
async def start_bg():
    logger.info("Starting background job loop…")
    asyncio.create_task(jobs.process_loop())
