"""
Random Log File Generator
Generates synthetic log files for testing log retrieval/AI systems.

Usage:
  python generate_logs.py
  # This will create ./logs/ with a few .log files filled with random entries.
"""

import os
import random
from datetime import datetime, timedelta

# -------- CONFIG --------
LOG_FOLDER = "./logs"
NUM_FILES = 3           # how many log files to create
LINES_PER_FILE = 200    # how many lines per file
# ------------------------

# Some sample log levels and events
LOG_LEVELS = ["INFO", "DEBUG", "WARNING", "ERROR", "CRITICAL"]
LOG_EVENTS = [
    "User logged in",
    "User logged out",
    "File uploaded",
    "File download failed",
    "Connection timeout",
    "Database error occurred",
    "Task completed successfully",
    "Retrying failed job",
    "Disk space low",
    "CPU usage high",
    "Memory leak detected",
    "Service restarted",
    "Authentication failed",
    "Payment processed",
    "Cache cleared"
]

def generate_random_logs(folder, num_files=NUM_FILES, lines_per_file=LINES_PER_FILE):
    print(f"Generating {num_files} log files in {folder}...")
    os.makedirs(folder, exist_ok=True)
    base_time = datetime.now()

    for i in range(num_files):
        file_path = os.path.join(folder, f"log_{i+1}.log")
        with open(file_path, "w") as f:
            timestamp = base_time - timedelta(days=random.randint(0, 90))  # random past day
            for _ in range(lines_per_file):
                level = random.choice(LOG_LEVELS)
                event = random.choice(LOG_EVENTS)
                log_line = f"{timestamp.strftime('%Y-%m-%d %H:%M:%S')} [{level}] - {event}\n"
                f.write(log_line)
                # step time forward randomly
                timestamp += timedelta(seconds=random.randint(30, 300))
        print(f"Generated {file_path} with {lines_per_file} lines.")

if __name__ == "__main__":
    generate_random_logs(LOG_FOLDER)
    print(f"Done. Random logs are available in {LOG_FOLDER}/")
