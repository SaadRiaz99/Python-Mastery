def calc_net_salary(basic_pay, bonus=5000):
    gross = basic_pay + bonus
    tax = gross * 0.10
      net = gross - tax
    return round(net_salry, 2)

print(calc_net_salary(60000))