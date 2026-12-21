from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

load_dotenv()

db_URL=os.getenv("DATABASE_URL")

engine=create_engine(db_URL)

Session_Local=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base=declarative_base