import json
from collections import defaultdict

attempts = defaultdict(int)

with open("config/rules.json") as f:
    rules = json.load(f)

def analyze_request(ip, request):
    attempts[ip] += 1

    for payload in rules["sql_injection"]:
        if payload.lower() in request.lower():
            return "BLOCKED: SQL Injection"

    for payload in rules["xss"]:
        if payload.lower() in request.lower():
            return "BLOCKED: XSS"

    if attempts[ip] > rules["brute_force_limit"]:
        return "BLOCKED: Brute Force"

    return "ALLOWED"
