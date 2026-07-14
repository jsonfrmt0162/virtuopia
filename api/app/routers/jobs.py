import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, joinedload

from app.db.session import get_db
from app.dependencies import get_current_user, require_roles
from app.models import Job, User
from app.schemas import JobCreate, JobOut, JobStatusUpdate

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.get("", response_model=list[JobOut])
def list_jobs(
    search: str | None = Query(default=None),
    status_filter: str = Query(default="open", alias="status"),
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    stmt = select(Job).options(joinedload(Job.client)).order_by(Job.created_at.desc())
    if status_filter != "all":
        stmt = stmt.where(Job.status == status_filter)
    if search:
        term = f"%{search}%"
        stmt = stmt.where(or_(Job.title.ilike(term), Job.description.ilike(term), Job.required_skills.ilike(term)))
    return db.scalars(stmt).unique().all()


@router.get("/mine", response_model=list[JobOut])
def my_jobs(current_user: User = Depends(require_roles("client")), db: Session = Depends(get_db)):
    stmt = select(Job).where(Job.client_id == current_user.id).options(joinedload(Job.client)).order_by(Job.created_at.desc())
    return db.scalars(stmt).unique().all()


@router.post("", response_model=JobOut, status_code=status.HTTP_201_CREATED)
def create_job(payload: JobCreate, current_user: User = Depends(require_roles("client")), db: Session = Depends(get_db)):
    if payload.budget_max < payload.budget_min:
        raise HTTPException(400, "Maximum budget must be greater than or equal to minimum budget")
    job = Job(client_id=current_user.id, **payload.model_dump())
    db.add(job)
    db.commit()
    return db.scalar(select(Job).where(Job.id == job.id).options(joinedload(Job.client)))


@router.patch("/{job_id}/status", response_model=JobOut)
def update_job_status(job_id: uuid.UUID, payload: JobStatusUpdate, current_user: User = Depends(require_roles("client", "admin")), db: Session = Depends(get_db)):
    job = db.get(Job, job_id)
    if not job:
        raise HTTPException(404, "Job not found")
    if current_user.role != "admin" and job.client_id != current_user.id:
        raise HTTPException(403, "You cannot update this job")
    job.status = payload.status
    db.commit()
    return db.scalar(select(Job).where(Job.id == job.id).options(joinedload(Job.client)))
