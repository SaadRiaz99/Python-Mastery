import pytest
from fastapi.testclient import TestClient

from solution_app import app, enrollments

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_enrollments():
    enrollments.clear()


def test_create_enrollment_returns_201_and_response_schema():
    response = client.post(
        "/enrollments",
        json={
            "student_name": "Ali Khan",
            "course": "Python",
            "email": "ali@example.com",
        },
    )

    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "student_name": "Ali Khan",
        "course": "Python",
        "email": "ali@example.com",
    }


def test_invalid_email_returns_422():
    response = client.post(
        "/enrollments",
        json={
            "student_name": "Ali Khan",
            "course": "Python",
            "email": "not-an-email",
        },
    )

    assert response.status_code == 422


def test_short_student_name_returns_422():
    response = client.post(
        "/enrollments",
        json={
            "student_name": "A",
            "course": "Python",
            "email": "ali@example.com",
        },
    )

    assert response.status_code == 422


def test_unknown_field_returns_422():
    response = client.post(
        "/enrollments",
        json={
            "student_name": "Ali Khan",
            "course": "Python",
            "email": "ali@example.com",
            "unexpected": "value",
        },
    )

    assert response.status_code == 422


def test_duplicate_email_returns_409():
    payload = {
        "student_name": "Ali Khan",
        "course": "Python",
        "email": "ali@example.com",
    }
    client.post("/enrollments", json=payload)

    response = client.post("/enrollments", json=payload)

    assert response.status_code == 409
    assert response.json()["detail"] == "Email is already enrolled"


def test_missing_enrollment_returns_404():
    response = client.get("/enrollments/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Enrollment not found"


def test_filter_enrollments_by_course():
    client.post(
        "/enrollments",
        json={
            "student_name": "Ali Khan",
            "course": "Python",
            "email": "ali@example.com",
        },
    )
    client.post(
        "/enrollments",
        json={
            "student_name": "Sara Khan",
            "course": "JavaScript",
            "email": "sara@example.com",
        },
    )

    response = client.get("/enrollments/by-course/python")

    assert response.status_code == 200
    assert [item["student_name"] for item in response.json()] == ["Ali Khan"]
