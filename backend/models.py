from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from database import Base
import datetime
import enum

class UserRole(enum.Enum):
    ADMIN = "管理员"
    FINANCE = "财务"
    ANALYST = "分析师"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    hashed_password = Column(String(255))
    full_name = Column(String(100))
    role = Column(String(20), default=UserRole.ANALYST.value)
    department = Column(String(100))
    contact = Column(String(50))
    avatar = Column(String(500))

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, index=True)
    industry = Column(String(100))
    contact_person = Column(String(50))
    region = Column(String(50))
    logo = Column(String(500))

class ServiceProject(Base):
    __tablename__ = "service_projects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), index=True)
    category = Column(String(50))  # e.g., 软件开发, 咨询, 维护
    billing_type = Column(String(50)) # e.g., 按次, 按年, 总包

class ServiceFeeRecord(Base):
    __tablename__ = "service_fee_records"
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("service_projects.id"))
    customer_id = Column(Integer, ForeignKey("customers.id"))
    amount = Column(Float)
    billing_date = Column(DateTime, default=datetime.datetime.utcnow)
    status = Column(String(20), default="已确认") # 已确认, 待支付, 已作废
    remark = Column(String(255))

    project = relationship("ServiceProject")
    customer = relationship("Customer")
