from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from enum import Enum
from sqlalchemy import Enum as SqlalchemyEnum

class StatusCourse(str, Enum):
    OPEN = 'OPEN'
    CLOSED = 'CLOSED'
    

class CourseModel(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    status = Column(SqlalchemyEnum(StatusCourse), default=StatusCourse.OPEN)
    
    enrollments = relationship(
        "EnrollmentModel", 
        back_populates="course",
        uselist=True
    )