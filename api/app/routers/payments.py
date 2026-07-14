import uuid
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.core.config import settings
from app.db.session import get_db
from app.dependencies import get_current_user, require_roles
from app.models import Contract, Payment, User
from app.schemas import PaymentCreate, PaymentOut, PaymentStatusUpdate

router = APIRouter(prefix="/payments", tags=["Payments"])


def payment_query():
    return select(Payment).options(
        joinedload(Payment.contract).joinedload(Contract.client),
        joinedload(Payment.contract).joinedload(Contract.va),
        joinedload(Payment.client),
        joinedload(Payment.va),
    )


@router.post("", response_model=PaymentOut, status_code=status.HTTP_201_CREATED)
def create_payment(payload: PaymentCreate, current_user: User = Depends(require_roles("client")), db: Session = Depends(get_db)):
    contract = db.get(Contract, payload.contract_id)
    if not contract or contract.client_id != current_user.id:
        raise HTTPException(404, "Contract not found")
    gross = payload.gross_amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    fee_rate = Decimal(str(settings.platform_fee_percent)) / Decimal("100")
    fee = (gross * fee_rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    payment = Payment(
        contract_id=contract.id,
        client_id=contract.client_id,
        va_id=contract.va_id,
        gross_amount=gross,
        platform_fee=fee,
        va_amount=gross - fee,
        external_reference=payload.external_reference,
        notes=payload.notes,
    )
    db.add(payment)
    db.commit()
    return db.scalar(payment_query().where(Payment.id == payment.id))


@router.get("", response_model=list[PaymentOut])
def my_payments(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    stmt = payment_query().order_by(Payment.created_at.desc())
    if current_user.role == "client":
        stmt = stmt.where(Payment.client_id == current_user.id)
    elif current_user.role == "va":
        stmt = stmt.where(Payment.va_id == current_user.id)
    return db.scalars(stmt).unique().all()


@router.patch("/{payment_id}/status", response_model=PaymentOut)
def update_payment_status(payment_id: uuid.UUID, payload: PaymentStatusUpdate, _: User = Depends(require_roles("admin")), db: Session = Depends(get_db)):
    payment = db.get(Payment, payment_id)
    if not payment:
        raise HTTPException(404, "Payment not found")
    if payload.status == "released" and payment.status != "funded":
        raise HTTPException(400, "Only funded payments can be released")
    payment.status = payload.status
    if payload.external_reference is not None:
        payment.external_reference = payload.external_reference
    payment.released_at = datetime.now(timezone.utc) if payload.status == "released" else payment.released_at
    db.commit()
    return db.scalar(payment_query().where(Payment.id == payment.id))
