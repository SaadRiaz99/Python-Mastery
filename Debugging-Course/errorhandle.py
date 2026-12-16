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


# #Day6
# import pandas as pd

# data ={
#     "name": ["Ali", "Ahmed", "Ayesha" ,"Saad Bin Riaz"],
#     "age": [25, 30, 22, 19],
#     "city": ["Lahore", "Karachi", "Islamabad", "Jhang"]
# }
# df = pd.DataFrame(data)

# def get_city(payload = df ):
#     try:
#         return payload[["name", "age", "city"]].iloc[3]
#     except KeyError:
#         return "Not Found"

# print(get_city())



# # Day 6 last test

def process_order(order, discount_pct :int = 0):
    if discount_pct < 0 or discount_pct > 100:
        raise ValueError("Discount percentage must be between 0 and 100.")

    try:
        raw_price = order["item"]["price"]
        qty = order["item"]["qty"]
        total = raw_price * qty
        final_amount = total - (total * discount_pct / 100)
        return final_amount          # Trap 1: typo inside try block
    except KeyError:
        return "Missing order data"
    finally:
        print("Order processed")        # Trap 2: return inside finally

print(process_order({"item": {"price": 100, "qty": 2}}, discount_pct=10))