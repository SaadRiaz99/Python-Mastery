import sys
import logging
total_processed = 0

def process_batch(items, log : list =[] ,total_processed :int= 0):
    if log is None:
        log = []
    result = []
    for idx in range(len(items)):   # Trap 1: loop range
        val = items[idx] * 2
        # breakpoint()                    # Trap 2: live inspection point
        result.append(val)
        log.append(val)                 # Trap 3: default list behavior
    total_processed += len(result)      # Trap 4: variable scope
    return result, log, total_processed

def recur_step(n):
    if n <= 0:
        return "base"
    return recur_step(n - 1)            # Trap 5: recursion direction

batch_a, log_a, total_a = process_batch([10, 20, 30])
batch_b, log_b, total_b = process_batch([5, 15])
print("Logs:", log_a, log_b)
print("Recur:", recur_step(2))
print("Total processed:", total_a, total_b)