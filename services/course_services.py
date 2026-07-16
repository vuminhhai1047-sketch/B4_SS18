from sqlalchemy.orm import Session, joinedload
from app.models.enrollment_model import EnrollmentModel, StatusEnrollment
from app.models.student_model import StudentModel, StatusStudent
from app.models.course_model import CourseModel
from app.schema.course_schema import FullCourseSchema


def get_course_service(id: int, db: Session):
    course_db = db.query(CourseModel).options(
        joinedload(CourseModel.enrollments).
        joinedload(EnrollmentModel.student)
    ).filter(CourseModel.id == id).first()
    
    if not course_db:
        return 'Not found'
    
    list_student = []
    
    for enrollment in course_db.enrollments:
        is_valid_enrollment = enrollment.status in [StatusEnrollment.STUDYING, StatusEnrollment.COMPLETED]
        is_valid_student = enrollment.student.status == StatusStudent.ACTIVE
        
        if is_valid_enrollment and is_valid_student:
            list_student.append({
                "id": enrollment.student.id,
                "full_name": enrollment.student.full_name,
                "email": enrollment.student.email
            })
    
    return FullCourseSchema(
        course_id= course_db.id,
        course_name= course_db.name,
        total_students=len(list_student),
        students=list_student
    )