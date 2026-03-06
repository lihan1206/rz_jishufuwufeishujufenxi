from fastapi import FastAPI, Depends, HTTPException, status, UploadFile, File
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List, Optional
import pandas as pd
import io
import os

import models, schemas, database, auth
from database import engine, get_db
from sqlalchemy import func

# 创建表结构
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="技术服务费数据分析与可视化系统 API", version="1.0.0")

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------- 用户认证 -----------------

@app.post("/token", response_model=schemas.Token)
async def login_for_access_token(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    user = auth.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me", response_model=schemas.User)
async def read_users_me(current_user: models.User = Depends(auth.get_current_active_user)):
    return current_user

# ----------------- 数据管理 (费用记录) -----------------

@app.get("/records/", response_model=List[schemas.FeeRecord])
def read_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    records = db.query(models.ServiceFeeRecord).offset(skip).limit(limit).all()
    return records

@app.post("/records/", response_model=schemas.FeeRecord)
def create_record(record: schemas.FeeRecordCreate, db: Session = Depends(get_db)):
    db_record = models.ServiceFeeRecord(**record.model_dump())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

@app.delete("/records/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    db_record = db.query(models.ServiceFeeRecord).filter(models.ServiceFeeRecord.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="记录未找到")
    db.delete(db_record)
    db.commit()
    return {"message": "删除成功"}

# ----------------- 数据分析/仪表盘 -----------------

@app.get("/stats/overview")
def get_stats_overview(db: Session = Depends(get_db)):
    total_revenue = db.query(func.sum(models.ServiceFeeRecord.amount)).scalar() or 0
    customer_count = db.query(models.Customer).count()
    project_count = db.query(models.ServiceProject).count()
    return {
        "total_revenue": total_revenue,
        "customer_count": customer_count,
        "project_count": project_count
    }

@app.get("/stats/revenue_trend")
def get_revenue_trend(db: Session = Depends(get_db)):
    results = db.query(
        func.date_format(models.ServiceFeeRecord.billing_date, '%Y-%m').label('month'),
        func.sum(models.ServiceFeeRecord.amount).label('amount')
    ).group_by(func.date_format(models.ServiceFeeRecord.billing_date, '%Y-%m')).order_by('month').all()
    return [{"month": r[0], "amount": r[1]} for r in results]

# ----------------- 导入导出 -----------------

@app.post("/data/import")
async def import_data(file: UploadFile = File(...), db: Session = Depends(get_db)):
    contents = await file.read()
    df = pd.read_excel(io.BytesIO(contents))
    # 记录导入日志 (此处简化逻辑，仅演示)
    # 需根据 Excel 列名匹配模型并入库
    return {"message": "导入预览成功", "count": len(df)}

# ----------------- 基础数据管理 -----------------

@app.get("/customers/", response_model=List[schemas.Customer])
def read_customers(db: Session = Depends(get_db)):
    return db.query(models.Customer).all()

@app.get("/projects/", response_model=List[schemas.Project])
def read_projects(db: Session = Depends(get_db)):
    return db.query(models.ServiceProject).all()
