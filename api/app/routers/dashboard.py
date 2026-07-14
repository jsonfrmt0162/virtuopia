from decimal import Decimal

from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.db.session import get_db
from app.dependencies import get_current_user
from app.models import Application, Contract, Job, Payment, User, VAProfile
from app.schemas import DashboardStats

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("", response_model=DashboardStats)
def dashboard(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role == "admin":
        cards = [
            {"label": "Registered VAs", "value": db.scalar(select(func.count()).select_from(User).where(User.role == "va")) or 0, "icon": "users"},
            {"label": "Clients", "value": db.scalar(select(func.count()).select_from(User).where(User.role == "client")) or 0, "icon": "building"},
            {"label": "Open Jobs", "value": db.scalar(select(func.count()).select_from(Job).where(Job.status == "open")) or 0, "icon": "briefcase"},
            {"label": "Platform Revenue", "value": float(db.scalar(select(func.coalesce(func.sum(Payment.platform_fee), 0)).where(Payment.status == "released")) or 0), "icon": "wallet", "money": True},
        ]
        payments = db.scalars(select(Payment).options(joinedload(Payment.contract), joinedload(Payment.client), joinedload(Payment.va)).order_by(Payment.created_at.desc()).limit(5)).unique().all()
        jobs = db.scalars(select(Job).options(joinedload(Job.client)).order_by(Job.created_at.desc()).limit(5)).unique().all()
        return DashboardStats(cards=cards, recent_jobs=jobs, recent_payments=payments)

    if current_user.role == "client":
        cards = [
            {"label": "My Jobs", "value": db.scalar(select(func.count()).select_from(Job).where(Job.client_id == current_user.id)) or 0, "icon": "briefcase"},
            {"label": "Applications", "value": db.scalar(select(func.count()).select_from(Application).join(Job).where(Job.client_id == current_user.id)) or 0, "icon": "file"},
            {"label": "Active Contracts", "value": db.scalar(select(func.count()).select_from(Contract).where(Contract.client_id == current_user.id, Contract.status == "active")) or 0, "icon": "handshake"},
            {"label": "Funded", "value": float(db.scalar(select(func.coalesce(func.sum(Payment.gross_amount), 0)).where(Payment.client_id == current_user.id, Payment.status.in_(["funded", "released"]))) or 0), "icon": "wallet", "money": True},
        ]
        apps = db.scalars(select(Application).join(Job).where(Job.client_id == current_user.id).options(joinedload(Application.job).joinedload(Job.client), joinedload(Application.va)).order_by(Application.created_at.desc()).limit(5)).unique().all()
        jobs = db.scalars(select(Job).where(Job.client_id == current_user.id).options(joinedload(Job.client)).order_by(Job.created_at.desc()).limit(5)).unique().all()
        return DashboardStats(cards=cards, recent_jobs=jobs, recent_applications=apps)

    cards = [
        {"label": "Applications", "value": db.scalar(select(func.count()).select_from(Application).where(Application.va_id == current_user.id)) or 0, "icon": "file"},
        {"label": "Active Contracts", "value": db.scalar(select(func.count()).select_from(Contract).where(Contract.va_id == current_user.id, Contract.status == "active")) or 0, "icon": "handshake"},
        {"label": "Available Jobs", "value": db.scalar(select(func.count()).select_from(Job).where(Job.status == "open")) or 0, "icon": "briefcase"},
        {"label": "Total Earnings", "value": float(db.scalar(select(func.coalesce(func.sum(Payment.va_amount), 0)).where(Payment.va_id == current_user.id, Payment.status == "released")) or 0), "icon": "wallet", "money": True},
    ]
    apps = db.scalars(select(Application).where(Application.va_id == current_user.id).options(joinedload(Application.job).joinedload(Job.client), joinedload(Application.va)).order_by(Application.created_at.desc()).limit(5)).unique().all()
    jobs = db.scalars(select(Job).where(Job.status == "open").options(joinedload(Job.client)).order_by(Job.created_at.desc()).limit(5)).unique().all()
    return DashboardStats(cards=cards, recent_jobs=jobs, recent_applications=apps)
