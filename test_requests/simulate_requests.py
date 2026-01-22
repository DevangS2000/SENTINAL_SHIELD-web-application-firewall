import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from waf.waf_engine import process_request


tests = [
    ("192.168.1.10", "/index.html"),
    ("192.168.1.15", "admin' OR '1'='1"),
    ("192.168.1.20", "<script>alert('XSS')</script>")
]

for ip, req in tests:
    print(process_request(ip, req))
