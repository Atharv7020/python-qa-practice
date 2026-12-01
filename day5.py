import json
# --- Exercise 1: Parse Raw API JSON ---

def extract_response_summary(raw_json):
    payload = json.loads(raw_json)

    request_id = payload.get("request_id")
    status = payload.get("meta", {}).get("status")
    confidence = payload.get("result", {}).get("confidence",0.0)
    is_valid = status == 200 and confidence >= 0.75

    return{
        "request_id" : request_id,
        "status" : status,
        "confidence" : confidence,
        "is_valid": is_valid,
    }

raw_response = """
{
    "request_id": "REQ-409",
    "meta": {
        "status": 200,
        "latency_ms": 412
    },
    "result": {
        "verdict": "approved",
        "confidence": 0.88,
        "flagged": false
    }
}
"""
summary = extract_response_summary(raw_response)
print(summary)
assert summary["request_id"] == "REQ-409"
assert summary["status"] == 200 
assert summary["confidence"] == 00.88
assert summary["is_valid"] is True

print("Exercise One Passed")

# --- Exercise 2: JSON File Writer & Reader ---

def save_to_json(filepath, data):
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def load_from_json(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)
    

sample_report = {
    "suite": "vesta_smoke_tests",
    "environment": "staging",
    "passed": 18,
    "failed": 2,
    "is_release_ready": False,
}

save_to_json("test_report.json", sample_report)
loaded_report = load_from_json("test_report.json")
print(loaded_report)

assert loaded_report["suite"] == "vesta_smoke_tests"
assert loaded_report["failed"] == 2
assert loaded_report["is_release_ready"] is False

print("Exercise 2 passed")

# --- Exercise 3: End-to-End JSON Audit Pipeline ---

raw_agent_logs = [
    {"query_id": "Q101", "confidence": 0.91},
    {"query_id": "Q102", "confidence": 0.62},
    {"query_id": "Q103"},
    {"query_id": "Q104", "confidence": 0.75},
]

def audit_log_file(input_path, output_path, threshold=0.75):
    logs = load_from_json(input_path)
    failed_ids = []
    for log in logs:
        confidence = log.get("confidence", 0.0)
        if confidence < threshold:
            failed_ids.append(log.get("query_id"))

    total = len(logs)
    failed_count = len(failed_ids)

    if total == 0:
        pass_rate = 0.0
    else:
        passed_count = total - failed_count
        pass_rate = round((passed_count / total) * 100, 2)

    report = {
        "total_checked" : total,
        "failed_count" : failed_count,
        "failed_ids" : failed_ids,
        "passed_rate" : pass_rate
    }

    save_to_json(output_path, report)
    return report

save_to_json("raw_logs.json", raw_agent_logs)
audit_log_file("raw_logs.json", "audit_summary.json")
saved_summary = load_from_json("audit_summary.json")

print(saved_summary)
assert saved_summary["total_checked"] == 4
assert saved_summary["failed_count"] == 2
assert saved_summary["failed_ids"] == ["Q102", "Q103"]
assert saved_summary["passed_rate"] == 50
# print("EXERCISE 3 PASSED")

# --- Mini-Drill: Slow API Endpoint Detector ---
api_metrics = [
    {"endpoint": "/login", "latency_ms": 180},
    {"endpoint": "/search", "latency_ms": 640},
    {"endpoint": "/checkout"},
    {"endpoint": "/orders", "latency_ms": 500},
    {"endpoint": "/reports", "latency_ms": 820},
]


def find_slow_endpoints(input_path, output_path, max_ms=500):
    metrics = load_from_json(input_path)
    slow_endpoints = []
    for metric in metrics:
        latency_ms = metric.get("latency_ms", 0)
        if latency_ms > max_ms:
            slow_endpoints.append(metric.get("endpoint"))

    total = len(metrics)
    slow_count = len(slow_endpoints)
    summary = {
        "total_endpoints": total,
        "slow_count": slow_count,
        "slow_endpoints": slow_endpoints
    }

    save_to_json(output_path, summary)
    return summary


save_to_json("api_metrics.json",api_metrics)
find_slow_endpoints("api_metrics.json", "slow_report.json")
saved_report = load_from_json("slow_report.json")
print(saved_report)

assert saved_report["total_endpoints"] == 5
assert saved_report["slow_count"] == 2
assert saved_report["slow_endpoints"] == ["/search", "/reports"]

print("MINI-DRILL PASSED")