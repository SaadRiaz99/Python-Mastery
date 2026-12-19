class ApiError(Exception):
    pass

def fetch_user(user_id: int) -> dict:
    try:
        if user_id <= 0:
            raise ValueError("Invalid user id")
        return {"id": user_id}
    except Exception as exc:
        raise ApiError("User lookup failed") from exc

print(fetch_user(-1))