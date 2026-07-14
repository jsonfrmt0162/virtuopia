from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, joinedload

from app.db.session import get_db
from app.dependencies import get_current_user, require_roles
from app.models import Application, Contract, Job, User
from app.schemas import ContractCreate, ContractOut

router = APIRouter(prefix="/contracts", tags=["Contracts"])


@router.post("", response_model=ContractOut, status_code=status.HTTP_201_CREATED)
def create_contract(payload: ContractCreate, current_user: User = Depends(require_roles("client")), db: Session = Depends(get_db)):
    application = db.scalar(select(Application).where(Application.id == payload.application_id).options(joinedload(Application.job)))
    if not application:
        raise HTTPException(404, "Application not found")
    if application.job.client_id != current_user.id:
        raise HTTPException(403, "You cannot create this contract")
    if application.status != "accepted":
        raise HTTPException(400, "Accept the application before creating a contract")

    existing = db.scalar(select(Contract).where(Contract.job_id == application.job_id, Contract.va_id == application.va_id))
    if existing:
        raise HTTPException(409, "A contract already exists for this VA and job")

    contract = Contract(
        job_id=application.job_id,
        client_id=current_user.id,
        va_id=application.va_id,
        title=application.job.title,
        rate=application.proposed_rate,
        hours_per_week=payload.hours_per_week,
        start_date=payload.start_date,
    )
    application.status = "accepted"
    application.job.status = "closed"
    db.add(contract)
    db.commit()
    stmt = select(Contract).where(Contract.id == contract.id).options(joinedload(Contract.client), joinedload(Contract.va))
    return db.scalar(stmt)


@router.get("", response_model=list[ContractOut])
def my_contracts(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    stmt = select(Contract).options(joinedload(Contract.client), joinedload(Contract.va)).order_by(Contract.created_at.desc())
    if current_user.role == "client":
        stmt = stmt.where(Contract.client_id == current_user.id)
    elif current_user.role == "va":
        stmt = stmt.where(Contract.va_id == current_user.id)
    elif current_user.role != "admin":
        stmt = stmt.where(or_(Contract.client_id == current_user.id, Contract.va_id == current_user.id))
    return db.scalars(stmt).unique().all()
