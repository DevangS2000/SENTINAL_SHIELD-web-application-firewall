from datetime import datetime
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "waf_logs.txt")

def log_event(ip, request, result):
    os.makedirs(LOG_DIR, exist_ok=True)  # auto-create logs folder
    with open(LOG_FILE, "a") as f:
        f.write(
            f"[{datetime.now()}] IP={ip} REQUEST={request} RESULT={result}\n"
        )
