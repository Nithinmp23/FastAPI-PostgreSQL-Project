from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://nithin:12345678@localhost: 5432/telusko"

engine = create_engine(db_url)
sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
