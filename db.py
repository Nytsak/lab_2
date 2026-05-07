from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
import time

DATABASE_URL = os.getenv("DATABASE_URL")

engine = None

# чекаємо поки БД підніметься
for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        engine.connect()
        print("✅ DB connected")
        break
    except Exception:
        print("⏳ Waiting for DB...")
        time.sleep(2)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()