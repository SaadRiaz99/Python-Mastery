from pydantic import BaseModel, ConfigDict, Field


class EnrollmentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    student_name: str = Field(min_length=2, max_length=50)
    course: str = Field(min_length=2, max_length=80)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class EnrollmentResponse(BaseModel):
    id: int
    student_name: str
    course: str
    email: str

