import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.db.session import get_db
from app.dependencies import require_roles
from app.models import Application, Job, User
from app.schemas import ApplicationCreate, ApplicationOut, ApplicationStatusUpdate

router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("", response_model=ApplicationOut, status_code=status.HTTP_201_CREATED)
def create_application(payload: ApplicationCreate, current_user: User = Depends(require_roles("va")), db: Session = Depends(get_db)):
    job = db.get(Job, payload.job_id)
    if not job or job.status != "open":
        raise HTTPException(404, "Open job not found")
    application = Application(va_id=current_user.id, **payload.model_dump())
    db.add(application)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "You already applied for this job")
    stmt = select(Application).where(Application.id == application.id).options(joinedload(Application.job).joinedload(Job.client), joinedload(Application.va))
    return db.scalar(stmt)


@router.get("/mine", response_model=list[ApplicationOut])
def my_applications(current_user: User = Depends(require_roles("va")), db: Session = Depends(get_db)):
    stmt = select(Application).where(Application.va_id == current_user.id).options(joinedload(Application.job).joinedload(Job.client), joinedload(Application.va)).order_by(Application.created_at.desc())
    return db.scalars(stmt).unique().all()


@router.get("/client", response_model=list[ApplicationOut])
def client_applications(current_user: User = Depends(require_roles("client")), db: Session = Depends(get_db)):
    stmt = select(Application).join(Job).where(Job.client_id == current_user.id).options(joinedload(Application.job).joinedload(Job.client), joinedload(Application.va)).order_by(Application.created_at.desc())
    return db.scalars(stmt).unique().all()


@router.patch("/{application_id}/status", response_model=ApplicationOut)
def update_application_status(application_id: uuid.UUID, payload: ApplicationStatusUpdate, current_user: User = Depends(require_roles("client")), db: Session = Depends(get_db)):
    application = db.scalar(select(Application).where(Application.id == application_id).options(joinedload(Application.job)))
    if not application:
        raise HTTPException(404, "Application not found")
    if application.job.client_id != current_user.id:
        raise HTTPException(403, "You cannot update this application")
    application.status = payload.status
    db.commit()
    stmt = select(Application).where(Application.id == application.id).options(joinedload(Application.job).joinedload(Job.client), joinedload(Application.va))
    return db.scalar(stmt)
