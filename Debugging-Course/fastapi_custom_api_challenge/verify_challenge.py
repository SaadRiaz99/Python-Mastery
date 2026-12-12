from fastapi.testclient import TestClient

from challenge_app import app

client = TestClient(app)

checks = [
    (
        "valid enrollment",
        client.post(
            "/enrollments",
            json={
                "student_name": "Ali Khan",
                "course": "Python",
                "email": "ali@example.com",
            },
        ),
        201,
    ),
    (
        "missing enrollment",
        client.get("/enrollments/999"),
        404,
    ),
]

for label, response, expected_status in checks:
    result = "PASS" if response.status_code == expected_status else "FAIL"
    print(f"{result}: {label} -> {response.status_code}, expected {expected_status}")
    if response.status_code != expected_status:
        print(f"  response: {response.json()}")

invalid_email_response = client.post(
    "/enrollments",
    json={
        "student_name": "Ali Khan",
        "course": "Python",
        "email": "not-an-email",
    },
)
email_error_found = any(
    error.get("loc") == ["body", "email"]
    and error.get("type") == "string_pattern_mismatch"
    for error in invalid_email_response.json().get("detail", [])
)
result = "PASS" if email_error_found else "FAIL"
print(
    f"{result}: invalid email -> "
    f"{invalid_email_response.status_code}, expected email pattern error"
)
if not email_error_found:
    print(f"  response: {invalid_email_response.json()}")

