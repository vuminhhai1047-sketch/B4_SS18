from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from enum import Enum
from sqlalchemy import Enum as SqlalchemyEnum

class StatusEnrollment(str, Enum):
    STUDYING = 'STUDYING'
    CANCELLED = 'CANCELLED'
    COMPLETED = 'COMPLETED'

class EnrollmentModel(Base):
    __tablename__ = 'enrollments'
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    status = Column(SqlalchemyEnum(StatusEnrollment), default=StatusEnrollment.STUDYING)
    
    student = relationship(
        "StudentModel", 
        back_populates="enrollments",
        uselist=False
    )
    
    course = relationship(
        "CourseModel", 
        back_populates="enrollments",
        uselist=False
    )