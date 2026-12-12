# FastAPI Custom API Debugging Challenge

A small, self-contained FastAPI exercise for practising request validation,
HTTP status codes, Pydantic schemas and API tests.

## API goal

The API manages course enrollments.

| Method | Path | Success |
|---|---|---|
| `POST` | `/enrollments` | `201` with the created enrollment |
| `GET` | `/enrollments/{enrollment_id}` | `200` with one enrollment |
| `GET` | `/enrollments/by-course/{course}` | `200` with matching enrollments |
| `GET` | `/health` | `200` with `{"status": "ok"}` |

Create an enrollment with:

```json
{
  "student_name": "Ali Khan",
  "course": "Python",
  "email": "ali@example.com"
}
```

The API must also:

- reject a blank/short name with `422`
- reject an invalid email with `422`
- reject duplicate email addresses with `409`
- return `404` for a missing enrollment
- reject unknown JSON fields with `422`

## Setup

From the repository root:

```powershell
python -m pip install -r Debugging-Course\fastapi_custom_api_challenge\requirements.txt
cd Debugging-Course\fastapi_custom_api_challenge
```

## Debug the challenge

Start with the intentionally broken application:

```powershell
python -m uvicorn challenge_app:app --reload
```

Run the diagnostic script:

```powershell
python verify_challenge.py
```

Use `/docs` and the script output to find the first failing layer. Do not edit
the tests or the expected request body.

## Verify the solution

The working reference is in `solution_app.py`.

```powershell
python -m uvicorn solution_app:app --reload
python -m pytest -q
```

## Learning workflow

1. Record the expected status code and response body.
2. Reproduce one failure and inspect the response details.
3. Decide whether the problem is routing, schema validation, service logic or
   response serialization.
4. Make the smallest fix.
5. Test the normal request and one invalid request.
6. Explain the root cause in your own words.

