import sys
import os
from sqlalchemy import create_engine
from database import engine

# 确保 backend 目录在 path 中
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import models
from seed import seed_data

def init_db():
    print("Initializing Database...")
    models.Base.metadata.create_all(bind=engine)
    seed_data()
    print("Database Initialized.")

if __name__ == "__main__":
    init_db()
