# original = [[1, 2], [3, 4]]
# alias = original            # Same list
# shallow = original.copy()   # Outer list new, inner lists still shared!

# shallow.append(99)
# shallow.insert(2, 19)
# print(original)   # [[1, 2], [3, 4]]  <- Not a trap!
# print(shallow)    # [[1, 2], [3, 4], 99]  <- Not a trap!


# # Day09 drill
# default_config = {"mode": "dev", "flags": ["debug"]}

# def make_user_config(base):
#     cfg = base.copy()
#     cfg["flags"].append("beta")
#     return cfg

# user_cfg = make_user_config(default_config)
# print("Default:", default_config)
# print("User:", user_cfg)


import copy

default_config = {
    "mode": ["dev"],
    "flags": ["debug"]
}

def make_user_config(base: dict) -> dict:
    cfg = copy.deepcopy(base)
    cfg["mode"].append("beta")
    return cfg

user_cfg = make_user_config(default_config)

# print("Default:", default_config)
# print("User:", user_cfg)        # {'mode': 'dev', 'flags': ['debug', 'beta']}


# lasttest
import copy

base = {"users": [{"name": "Ali"}]}
shallow = base.copy()
deep = copy.deepcopy(base)

shallow["users"][0]["name"] = "Bilal"
deep["users"][0]["name"] = "Zain"

print(base["users"][0]["name"])