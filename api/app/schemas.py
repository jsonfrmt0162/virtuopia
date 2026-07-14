import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

Role = Literal["va", "client", "admin"]


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=150)
    password: str = Field(min_length=8, max_length=128)
    role: Literal["va", "client"]


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: uuid.UUID
    email: EmailStr
    full_name: str
    role: Role
    is_active: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class VAProfileIn(BaseModel):
    title: str = "Virtual Assistant"
    bio: str = ""
    skills: str = ""
    hourly_rate: Decimal = Field(default=0, ge=0)
    experience_years: int = Field(default=0, ge=0, le=60)
    timezone: str = "Asia/Manila"
    availability: str = "Available"
    portfolio_url: str | None = None


class VAProfileOut(VAProfileIn):
    id: uuid.UUID
    user_id: uuid.UUID
    user: UserOut | None = None
    model_config = ConfigDict(from_attributes=True)


class BusinessProfileIn(BaseModel):
    business_name: str = ""
    industry: str = ""
    description: str = ""
    website: str | None = None
    company_size: str = "1-10"


class BusinessProfileOut(BusinessProfileIn):
    id: uuid.UUID
    user_id: uuid.UUID
    user: UserOut | None = None
    model_config = ConfigDict(from_attributes=True)


class JobCreate(BaseModel):
    title: str = Field(min_length=3, max_length=180)
    description: str = Field(min_length=20)
    required_skills: str = ""
    budget_type: Literal["hourly", "fixed"] = "hourly"
    budget_min: Decimal = Field(ge=0)
    budget_max: Decimal = Field(ge=0)


class JobStatusUpdate(BaseModel):
    status: Literal["open", "paused", "closed"]


class JobOut(JobCreate):
    id: uuid.UUID
    client_id: uuid.UUID
    status: str
    created_at: datetime
    client: UserOut | None = None
    model_config = ConfigDict(from_attributes=True)


class ApplicationCreate(BaseModel):
    job_id: uuid.UUID
    cover_letter: str = Field(min_length=20)
    proposed_rate: Decimal = Field(gt=0)


class ApplicationStatusUpdate(BaseModel):
    status: Literal["submitted", "shortlisted", "accepted", "rejected"]


class ApplicationOut(BaseModel):
    id: uuid.UUID
    job_id: uuid.UUID
    va_id: uuid.UUID
    cover_letter: str
    proposed_rate: Decimal
    status: str
    created_at: datetime
    job: JobOut | None = None
    va: UserOut | None = None
    model_config = ConfigDict(from_attributes=True)


class ContractCreate(BaseModel):
    application_id: uuid.UUID
    hours_per_week: int = Field(default=20, ge=1, le=80)
    start_date: date


class ContractOut(BaseModel):
    id: uuid.UUID
    job_id: uuid.UUID
    client_id: uuid.UUID
    va_id: uuid.UUID
    title: str
    rate: Decimal
    hours_per_week: int
    start_date: date
    status: str
    created_at: datetime
    client: UserOut | None = None
    va: UserOut | None = None
    model_config = ConfigDict(from_attributes=True)


class PaymentCreate(BaseModel):
    contract_id: uuid.UUID
    gross_amount: Decimal = Field(gt=0)
    external_reference: str | None = None
    notes: str = ""


class PaymentStatusUpdate(BaseModel):
    status: Literal["pending", "funded", "released", "refunded", "cancelled"]
    external_reference: str | None = None


class PaymentOut(BaseModel):
    id: uuid.UUID
    contract_id: uuid.UUID
    client_id: uuid.UUID
    va_id: uuid.UUID
    gross_amount: Decimal
    platform_fee: Decimal
    va_amount: Decimal
    status: str
    external_reference: str | None
    notes: str
    created_at: datetime
    released_at: datetime | None
    contract: ContractOut | None = None
    client: UserOut | None = None
    va: UserOut | None = None
    model_config = ConfigDict(from_attributes=True)


class DashboardStats(BaseModel):
    cards: list[dict]
    recent_jobs: list[JobOut] = []
    recent_applications: list[ApplicationOut] = []
    recent_payments: list[PaymentOut] = []
