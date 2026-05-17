from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:rituvipin123@localhost:5432/e_shop"
engine = create_engine(db_url)
session = sessionmaker(autoflush=False, autocommit=False, bind=engine)