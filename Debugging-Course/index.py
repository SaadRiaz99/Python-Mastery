# def calc_net_salary(basic_pay, bonus=5000):
#     gross = basic_pay + bonus
#     tax = gross * 0.10
#     net = gross - tax
#     return round(net, 2)

# print(calc_net_salary(60000))

# #Day 2 Task
# profiles = {
#     "u1": {"name": "Zain", "tags": ["python", "api"]},
#     "u2": {"name": "Hina", "tags": ["python", "api", "django"]},
#     "u3": {"name": "Hina", "tags": [    "python", "api", "django"]},
# }

# def first_tag(user_id):
#     user = profiles[user_id]
#     return user["tags"][0].upper()

# print(first_tag("u2"))
# print(first_tag("u3"))

# #Day 3 Task
# def add_task(task, tasks=[]):
#     tasks.append(task)
#     return tasks

# print(add_task("Read notes"))
# print(add_task("Practice Python"))



# def add_task(task, tasks=None):
#     if tasks is None:
#         tasks = []
#     tasks.append(task)
#     return tasks


# def sum_1_to_n(n):
#     total = 0
#     for i in range(1, n):
#         total += i
#     return total

# print(sum_1_to_n(5))



# #Practice Task Day 3
# def count_passing(scores, pass_mark=50):
#     passed = 0
#     for score in scores:
#         if score >= pass_mark:
#             passed += 1
#     return passed

# print(count_passing([20, 60, 70], 50))


# def collect_errors(err, bucket=[None]):
#     if bucket[0] is None:
#         bucket.clear()
#     bucket.append(err)
#     return bucket

# a = collect_errors("KeyError")
# b = collect_errors("IndexError")
# c = collect_errors("NoneTypeError")
# print(len(c))

# def set_discount(discount : int | float = None):
#     total_price = 1000
#     if discount is None:
#         discount = 0
#     # totaldiscount = discount * discount
#     totaldiscount = discount / 100 * total_price
#     totalp_price = total_price - totaldiscount
#     return totaldiscount

# print(set_discount(0))


#Day 4 Task
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

def process_order(order_id, amount):
    logging.info(f"Processing order {order_id}")
    if amount <= 0:
        logging.warning(f"Invalid amount {amount} for order {order_id}")
        return None
    logging.debug(f"Order {order_id} approved with amount {amount}")
    return amount

process_order(101, 0)