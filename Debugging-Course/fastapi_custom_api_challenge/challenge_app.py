"""Intentionally broken course-enrollment API.

The expected request and response contracts are documented in README.md.
Use the validation details and HTTP responses to locate each defect.
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Enrollment Debug Challenge")
enrollments: dict[int, dict] = {}


class EnrollmentCreate(BaseModel):
    learner_name: str
    course_title: str
    email: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/enrollments")
def create_enrollment(payload: EnrollmentCreate):
    enrollment_id = len(enrollments) + 1
    enrollment = {"id": enrollment_id, **payload.model_dump()}
    enrollments[enrollment_id] = enrollment
    return enrollment


@app.get("/enrollments/{enrollment_id}")
def get_enrollment(enrollment_id: int):
    return enrollments.get(enrollment_id)

