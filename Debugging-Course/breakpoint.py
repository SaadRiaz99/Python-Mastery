def calculate_total(prices):
    total = 0
    for price in prices:
        breakpoint()  # Execution yahan pause hogi
        total += price
    return total

print(calculate_total([100, 200, 300]))