# def calculate_total(prices):
#     total = 0
#     for price in prices:
#         breakpoint()  # Execution yahan pause hogi
#         total += price
#     return total

# print(calculate_total([100, 200, 300]))


def apply_bonus(salaries):
    updated = []
    for s in salaries:
        bonus = s * 0.10
        breakpoint()
        updated.append(s + bonus)
    return updated

result = apply_bonus([50000, 80000])


def apply_bonus(salaries):
    updated = []
    for s in salaries:
        bonus = s * 0.10
        breakpoint()
        updated.append(s + bonus)
    return updated

#:n (Next): Current line execute karke aglee line par jao (function ke andar nahi ghusna).
#:
#:s (Step): Current line par agar function call hai toh uske andar jao.
#:
#:c (Continue): Agle breakpoint tak ya program khatam hone tak normal chalao.
#:
#:p <expr> (Print): Variable ya expression ki value dekho (e.g., p x, p len(items)).
#:
#:pp <expr> (Pretty Print): Bade dictionary ya nested list ko saaf format mein dekho.
#:
#:l (List): Current line ke aas-paas ka code dekho.
#:
#:w (Where): Call stack dekho (kaunsa function kis function se call hua).
#:
#:r (Return): Current function ke return hone tak execute karo.
#:
#:q (Quit): Debugger band karke bahar niklo.




def calculate_cart(items):
    subtotal = 0
    for item in items:
        price = item["price"] * item["qty"]
        breakpoint()
        subtotal += price
    return subtotal

cart = [
    {"name": "Book", "price": 500, "qty": 2},
    {"name": "Pen", "price": 100, "qty": 3},
]

final_amount = calculate_cart(cart)