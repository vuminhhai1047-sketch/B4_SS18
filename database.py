from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine


DB_URL = 'mysql+pymysql://root:tiennamz@localhost/student_db'

engine = create_engine(DB_URL)

Base = declarative_base()

LocalSession = sessionmaker(
    autoflush=False,
    expire_on_commit=False,
    bind=engine
)

def get_db():
    db = LocalSession()
    try:
        yield db
        
    finally:
        db.close()
        