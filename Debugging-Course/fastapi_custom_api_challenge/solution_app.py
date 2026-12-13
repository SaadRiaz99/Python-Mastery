"""Working course-enrollment API."""

import json
from pathlib import Path

from fastapi import FastAPI, HTTPException, status

from schemas import EnrollmentCreate, EnrollmentResponse

app = FastAPI(title="Enrollment API")
DATA_FILE = Path(__file__).with_name("practice_enrollment.json")


def save_enrollments() -> None:
    records = [enrollment.model_dump() for enrollment in enrollments.values()]
    temporary_file = DATA_FILE.with_suffix(".json.tmp")
    temporary_file.write_text(
        json.dumps(records, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    temporary_file.replace(DATA_FILE)


def load_enrollments() -> dict[int, EnrollmentResponse]:
    if not DATA_FILE.exists():
        return {}

    records = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError(f"{DATA_FILE.name} must contain a JSON array")

    return {
        record["id"]: EnrollmentResponse.model_validate(record)
        for record in records
    }


enrollments = load_enrollments()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_enrollment(payload: EnrollmentCreate) -> EnrollmentResponse:
    if any(item.email == payload.email for item in enrollments.values()):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email is already enrolled",
        )

    enrollment_id = max(enrollments, default=0) + 1
    enrollment = EnrollmentResponse(id=enrollment_id, **payload.model_dump())
    enrollments[enrollment_id] = enrollment
    save_enrollments()
    return enrollment


@app.get(
    "/enrollments/by-course/{course}",
    response_model=list[EnrollmentResponse],
)
def get_enrollments_by_course(course: str) -> list[EnrollmentResponse]:
    return [
        enrollment
        for enrollment in enrollments.values()
        if enrollment.course.casefold() == course.casefold()
    ]


@app.get(
    "/enrollments/{enrollment_id}",
    response_model=EnrollmentResponse,
)
def get_enrollment(enrollment_id: int) -> EnrollmentResponse:
    enrollment = enrollments.get(enrollment_id)
    if enrollment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found",
        )
    return enrollment

