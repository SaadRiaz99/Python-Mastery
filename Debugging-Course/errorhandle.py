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
import pandas as pd

data ={
    "name": ["Ali", "Ahmed", "Ayesha"],
    "age": [25, 30, 22],
    "city": ["Lahore", "Karachi", "Islamabad"]
}
df = pd.DataFrame(data)

def get_city(payload = df, Data = df):
    try:
        return payload["user"]["city"]
    except KeyError:
        return "Not Found"

print(get_city({"user": {"city": "Lahore"}}))