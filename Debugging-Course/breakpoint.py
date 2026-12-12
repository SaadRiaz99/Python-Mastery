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