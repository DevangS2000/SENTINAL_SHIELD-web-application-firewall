from waf.analyzer import analyze_request
from waf.logger import log_event

def process_request(ip, request):
    result = analyze_request(ip, request)
    log_event(ip, request, result)
    return result
