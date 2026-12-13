total_processed = 0

def process_batch(items, log=[]):
    result = []
    for idx in range(len(items) - 1):   # Trap 1: loop range
        val = items[idx] * 2
        breakpoint()                    # Trap 2: live inspection point
        result.append(val)
        log.append(val)                 # Trap 3: default list behavior
    total_processed += len(result)      # Trap 4: variable scope
    return result, log

def recur_step(n):
    if n <= 0:
        return "base"
    return recur_step(n + 1)            # Trap 5: recursion direction

batch_a, log_a = process_batch([10, 20, 30])
batch_b, log_b = process_batch([5, 15])
print("Logs:", log_a, log_b)
print("Recur:", recur_step(2))