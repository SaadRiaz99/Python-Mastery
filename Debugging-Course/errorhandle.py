# def parse_score(raw):
#     try:
#         score = int(raw)
#         return score * 2   # Typo: `scrore` instead of `score` -> NameError!
#     except Exception:

#         return 0



# print(parse_score("10"))


# def apply_discount(price :int | None, percent :int | None) -> float:
#     if price < 0 or not (0 <= percent <= 100):
#         raise ValueError("Invalid price or discount percent.")
#     return price - (price * percent / 100)


# print(apply_discount(350000, 60))


#Day6
def get_city(payload):
    try:
        return payload["user"]["citty"]
    except KeyError:
        return "Not Found"

print(get_city({"user": {"city": "Lahore"}}))