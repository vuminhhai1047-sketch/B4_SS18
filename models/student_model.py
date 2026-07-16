from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from enum import Enum
from sqlalchemy import Enum as SqlalchemyEnum

class StatusStudent(str, Enum):
    ACTIVE = 'ACTIVE'
    INACTIVE = 'INACTIVE'
    

class StudentModel(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True)
    full_name = Column(String(50))
    email = Column(String(50), unique=True)
    status = Column(SqlalchemyEnum(StatusStudent), default=StatusStudent.ACTIVE)
    
    
    enrollments = relationship(
        "EnrollmentModel", 
        back_populates="student",
        uselist=True
    )