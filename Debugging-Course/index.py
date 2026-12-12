def calc_net_salary(basic_pay, bonus=5000):
    gross = basic_pay + bonus
    tax = gross * 0.10
    net = gross - tax
    return round(net, 2)

print(calc_net_salary(60000))

#Day 2 Task
profiles = {
    "u1": {"name": "Zain", "tags": ["python", "api"]},
    "u2": {"name": "Hina", "tags": ["python", "api", "django"]},
    "u3": {"name": "Hina", "tags": [    "python", "api", "django"]},
}

def first_tag(user_id):
    user = profiles[user_id]
    return user["tags"][0].upper()

print(first_tag("u2"))
print(first_tag("u3"))