from typing import Optional, List
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException
from ..models.models import Order, OrderStatus, User
from ..schemas.schemas import OrderCreateIn

def create_order(db: Session, user: User, body: OrderCreateIn) -> Order:
    order = Order(user_id=user.id, product_name=body.product_name, amount=body.amount, status=OrderStatus.pending)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

def list_orders(
    db: Session,
    user: User,
    status_filter: Optional[OrderStatus],
    from_date: Optional[datetime],
    to_date: Optional[datetime],
) -> List[Order]:
    stmt = select(Order).where(Order.user_id == user.id)
    if status_filter:
        stmt = stmt.where(Order.status == status_filter)
    if from_date:
        stmt = stmt.where(Order.created_at >= from_date)
    if to_date:
        stmt = stmt.where(Order.created_at <= to_date)
    stmt = stmt.order_by(Order.created_at.desc())
    return db.execute(stmt).scalars().all()

def cancel_order(db: Session, user: User, order_id: int) -> Order:
    order = db.get(Order, order_id)
    if not order or order.user_id != user.id:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.status != OrderStatus.pending:
        raise HTTPException(status_code=400, detail="Only pending orders can be cancelled")
    order.status = OrderStatus.cancelled
    db.commit()
    db.refresh(order)
    return order
