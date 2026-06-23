# messaging/audit_log.py

from config.settings import LOG_FILE
from datetime import datetime

def write_log(action, details):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | {action} | {details}\n")