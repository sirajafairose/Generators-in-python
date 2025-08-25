#Real-Time Log Stream Monitor

import time

def tail_logs(filename, keywords=None, poll_interval=1):
    """
    Generator to monitor a log file in real-time.
    Yields lines containing specified keywords.
    """
    keywords = keywords or ["ERROR", "WARNING"]
    with open(filename, "r") as f:
        # Move to the end of the file
        f.seek(0, 2)
        while True:
            line = f.readline()
            if not line:
                time.sleep(poll_interval)
                continue
            line = line.strip()
            if any(keyword in line for keyword in keywords):
                yield line


# --- Example usage ---
log_file = "app.log"

# Create a sample log file for demo
with open(log_file, "w") as f:
    f.write("INFO: Service started\n")

print("Monitoring log file (press Ctrl+C to stop):")
try:
    for log in tail_logs(log_file):
        print(log)
except KeyboardInterrupt:
    print("\n⚠️ Monitoring stopped by user.")
