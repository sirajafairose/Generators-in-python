#Infinite Task Scheduler

import itertools
import time
import random

def task_cycle(tasks):
    """Infinite generator cycling through tasks."""
    while True:
        for task in tasks:
            # lazily yield a tuple: (task_name, execution_time)
            yield (task, lambda: f"{task} executed in {random.uniform(0.1, 1.0):.2f}s")


# --- Example usage ---
tasks = ["Backup", "Cleanup", "Update", "Monitor"]

gen = task_cycle(tasks)

print("Running tasks (break after 10 iterations):")
for i in range(10):
    task, exec_time_logger = next(gen)   # manual iteration
    print(f"Iteration {i+1}: {task}")
    
    # Only log execution time if needed (lazy)
    if i % 3 == 0:   # pretend we log only every 3rd task
        print("   ⏱", exec_time_logger())
