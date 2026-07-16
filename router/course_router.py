from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from app.service.course_service import get_course_service


router = APIRouter(prefix='/course', tags=['Course'])


@router.get('/{course_id}/students')
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = get_course_service(course_id, db)
    
    if course == 'Not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='ID not found'
        )
    
    return course