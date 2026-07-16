from fastapi import FastAPI
from database import Base, engine
from app.router.course_router import router as router_course

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router_course)