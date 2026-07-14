from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.db.session import get_db
from app.dependencies import get_current_user, require_roles
from app.models import BusinessProfile, User, VAProfile
from app.schemas import BusinessProfileIn, BusinessProfileOut, VAProfileIn, VAProfileOut

router = APIRouter(prefix="/profiles", tags=["Profiles"])


@router.get("/va", response_model=list[VAProfileOut])
def list_va_profiles(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return db.scalars(select(VAProfile).options(joinedload(VAProfile.user))).unique().all()


@router.get("/va/me", response_model=VAProfileOut)
def get_my_va_profile(current_user: User = Depends(require_roles("va")), db: Session = Depends(get_db)):
    profile = db.scalar(select(VAProfile).where(VAProfile.user_id == current_user.id).options(joinedload(VAProfile.user)))
    if not profile:
        raise HTTPException(404, "VA profile not found")
    return profile


@router.put("/va/me", response_model=VAProfileOut)
def update_my_va_profile(payload: VAProfileIn, current_user: User = Depends(require_roles("va")), db: Session = Depends(get_db)):
    profile = db.scalar(select(VAProfile).where(VAProfile.user_id == current_user.id))
    if not profile:
        profile = VAProfile(user_id=current_user.id)
        db.add(profile)
    for key, value in payload.model_dump().items():
        setattr(profile, key, value)
    db.commit()
    return db.scalar(select(VAProfile).where(VAProfile.user_id == current_user.id).options(joinedload(VAProfile.user)))


@router.get("/business/me", response_model=BusinessProfileOut)
def get_my_business_profile(current_user: User = Depends(require_roles("client")), db: Session = Depends(get_db)):
    profile = db.scalar(select(BusinessProfile).where(BusinessProfile.user_id == current_user.id).options(joinedload(BusinessProfile.user)))
    if not profile:
        raise HTTPException(404, "Business profile not found")
    return profile


@router.put("/business/me", response_model=BusinessProfileOut)
def update_my_business_profile(payload: BusinessProfileIn, current_user: User = Depends(require_roles("client")), db: Session = Depends(get_db)):
    profile = db.scalar(select(BusinessProfile).where(BusinessProfile.user_id == current_user.id))
    if not profile:
        profile = BusinessProfile(user_id=current_user.id)
        db.add(profile)
    for key, value in payload.model_dump().items():
        setattr(profile, key, value)
    db.commit()
    return db.scalar(select(BusinessProfile).where(BusinessProfile.user_id == current_user.id).options(joinedload(BusinessProfile.user)))
