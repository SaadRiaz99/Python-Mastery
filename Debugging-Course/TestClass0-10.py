# import copy
from pathlib import Path

# # 1) Scope trap (UnboundLocalError)
# counter = 10
# def bump_counter(counter : int = counter ):
#     counter += 1
#     return counter
# print(bump_counter())  # UnboundLocalError: local variable 'counter' referenced before assignment

# # 2) Mutable default argument trap
# def append_tag(tag, tags : list = []):
#     tags.append(tag)
#     return tags
# print(append_tag("python"))  # ['python']
# print(append_tag("debug"))   # ['python', 'debug']  <- Not a

# # 3) finally override trap
# def status_code():
#     try:
#         return 200
#     finally:
#         print("Cleanup operation")

# print(status_code())  # 500  <- Not a trap!

# # 4) Shallow copy / aliasing trap
# config = {"db": {"host": "localhost"}, "ports": [5432]}
# backup = config.copy()
# shallow_copy = copy.deepcopy(config)
# backup["db"]["host"] = "prod-db"
# backup["ports"].append(6432)
# shallow_copy["db"]["host"] = "staging-db"
# shallow_copy["ports"].append(7432)
# print(config)        # {'db': {'host': 'prod-db'}, 'ports': [5432, 6432]}  <- Not a trap!
# print(shallow_copy)  # {'db': {'host': 'staging-db'}, 'ports': [5432, 7432]}  <- Not a trap!

# 5) Index-shift mutation + generator exhaustion
items = [1, 2, 3, 4, 5, 6]
stream = (x * 10 for x in items if x % 2 == 0)
for x in items:
    if x % 2 != 0:
        items.remove(x)
# print(list(stream))  # [20, 40]  <- Not a trap!
# 6) Safe file read + fail loudly (no broad except swallow)
def read_notes(file_path="notes.txt"):
    p = Path(file_path)
    if not p.exists():
        raise FileNotFoundError(f"Missing notes file: {p}")
    lines = [line.strip() for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        raise ValueError("notes.txt is empty")
    return lines
# print(read_notes())  # ['Note 1', 'Note 2', 'Note 3']  <- Not a trap!
# 7) 2-Mark Twist Logic: Implement safe_collect_unique(stream)
# Rules:
# - Consume any single-use iterable/generator once safely
# - Skip None and blank/whitespace-only strings
# - Deduplicate while preserving first-seen order
# - Do not mutate the caller's input
def safe_collect_unique(stream):
    result = []
    seen = set()


    for item in stream:
        if item is None:
            continue
        if isinstance(item, str) and not item.strip():
            continue

        
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result
data = [1, 2, 2, None, 3, "", " ", 1, 4]

print(safe_collect_unique(data))
    # TODO: apni logic yahan likho
    # raise NotImplementedError

stream = (x for x in [10, 20, 10, None, 30, 20])

print(safe_collect_unique(stream))

words = ["Python", "Java", "Python", None, " ", "C++", "Java"]

print(safe_collect_unique(words))