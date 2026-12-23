a = [1, 2]
b = [1, 2]
print(a == b)  # True
print(a is b)  # False

port = 0
if not port:
    port = 8000  # Trap! Valid 0 overwrite ho gaya

# Fix:
if port is None:
    port = 8000

print(0.1 + 0.2 == 0.3) 
# print(0.1 + 0.2)  # 0.30000000000000004
Num_0 =0.1
Num_1 =0.2
print(Num_0 + Num_1 == 0.3)  # False