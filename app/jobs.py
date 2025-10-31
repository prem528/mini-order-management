import asyncio
import logging
from sqlalchemy.orm import Session
from sqlalchemy import select
from .database import SessionLocal
from .models.models import Order, OrderStatus
from .config import PROCESS_INTERVAL_SECONDS

logger = logging.getLogger("processor")

async def process_loop():
    await asyncio.sleep(2)
    while True:
        db: Session = SessionLocal()
        try:
            pending = db.execute(select(Order).where(Order.status == OrderStatus.pending)).scalars().all()
            if pending:
                ids = [o.id for o in pending]
                logger.info(f"Found {len(pending)} pending: {ids}")
                for o in pending:
                    o.status = OrderStatus.processing
                db.commit()
                await asyncio.sleep(1.0)
                for o in pending:
                    o.status = OrderStatus.completed
                db.commit()
                logger.info(f"Completed: {ids}")
            else:
                logger.debug("No pending orders.")
        except Exception as e:
            logger.exception(f"Background processor error: {e}")
            db.rollback()
        finally:
            db.close()
        await asyncio.sleep(PROCESS_INTERVAL_SECONDS)
