# utils/helpers.py

from config.settings import LOG_FILE
from datetime import datetime

def log_event(action, details):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} | {action} | {details}\n")