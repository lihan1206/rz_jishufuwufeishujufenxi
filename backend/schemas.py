from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional, List

class UserBase(BaseModel):
    username: str
    full_name: Optional[str] = None
    role: str
    department: Optional[str] = None
    contact: Optional[str] = None
    avatar: Optional[str] = None

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class CustomerBase(BaseModel):
    name: str
    industry: Optional[str] = None
    contact_person: Optional[str] = None
    region: Optional[str] = None
    logo: Optional[str] = None

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ProjectBase(BaseModel):
    name: str
    category: str
    billing_type: str

class ProjectCreate(ProjectBase):
    pass

class Project(ProjectBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class FeeRecordBase(BaseModel):
    project_id: int
    customer_id: int
    amount: float
    billing_date: datetime
    status: str = "已确认"
    remark: Optional[str] = None

class FeeRecordCreate(FeeRecordBase):
    pass

class FeeRecord(FeeRecordBase):
    id: int
    project: Project
    customer: Customer
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
