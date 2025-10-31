from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime
from ..database import get_db
from ..deps import get_current_user
from ..models.models import OrderStatus, User
from ..schemas.schemas import OrderCreateIn, OrderOut
from ..controllers.orders_controller import create_order, list_orders, cancel_order

# Orders Router with prefix `/orders`
router = APIRouter(prefix="/orders", tags=["Orders"])


# Create a new order
# This route allows an authenticated user to place an order.
@router.post("", response_model=OrderOut, status_code=201)
def create(
    body: OrderCreateIn,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return create_order(db, user, body)


# Get list of orders of the logged-in user
# Supports optional filters:
# - status: filter orders by status (pending, processing, completed, cancelled)
# - from_date & to_date: filter by date range
@router.get("", response_model=List[OrderOut])
def list_my_orders(
    status: Optional[OrderStatus] = Query(None, description="Filter by status"),
    from_date: Optional[datetime] = Query(None),
    to_date: Optional[datetime] = Query(None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return list_orders(db, user, status, from_date, to_date)


# Cancel an order
# Only the owner of the order can cancel it, and only if it is still pending or processing.
@router.patch("/{order_id}/cancel", response_model=OrderOut)
def cancel(
    order_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return cancel_order(db, user, order_id)
