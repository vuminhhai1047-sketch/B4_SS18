from pydantic import BaseModel, ConfigDict

class StudentSchemaInCourse(BaseModel):
    id: int
    full_name: str
    email: str
    
    model_config = ConfigDict(from_attributes=True)
    
class FullCourseSchema(BaseModel):
    course_id: int
    course_name: str
    total_students: int
    students: list[StudentSchemaInCourse]