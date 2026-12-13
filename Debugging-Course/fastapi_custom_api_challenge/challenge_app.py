"""Intentionally broken course-enrollment API.

The expected request and response contracts are documented in README.md.
Use the validation details and HTTP responses to locate each defect.
"""

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from schemas import EnrollmentResponse,EnrollmentCreate
app = FastAPI(title="Enrollment Debug Challenge")
enrollments: dict[int, dict] = {}


class EnrollmentCreate(BaseModel):
    learner_name: str
    course_title: str
    email: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/enrollments",
          response_model= EnrollmentResponse,
          status_code=201)
def create_enrollment(payload: EnrollmentCreate) -> EnrollmentResponse:
    if any(item["email"] == payload.email for item in enrollments.values()):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email is already enrolled",
        )
    enrollment_id = len(enrollments) + 1
    enrollment = {"id": enrollment_id, **payload.model_dump()}
    enrollments[enrollment_id] = enrollment
    return enrollment


@app.get("/enrollments/by-course/{course}",
         response_model = list[EnrollmentResponse],
         status_code=200)
def get_enrollments_by_course(course: str):
    return [enrollment for enrollment in enrollments.values() if enrollment["course_title"] == course]

@app.get("/enrollments/{enrollment_id}",
         response_model=EnrollmentResponse,
         status_code=200)
def get_enrollment(enrollment_id: int):
    enrollment = enrollments.get(enrollment_id)
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found",
        )
    return enrollment

