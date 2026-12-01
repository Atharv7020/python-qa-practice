#--- Exercise 1: Test Run Summary Counter ---

results = ["PASS", "FAIL", "PASS", "PASS", "FAIL", "PASS"]

passed = 0
failed = 0

for status in results:
    if status == "PASS":
        passed = passed+1
    elif status == "FAIL":
        failed = failed +1

print(f"Summary: {passed} Passed | {failed} Failed")
    
# --- Exercise 2: Flaky API Retry Loop ---

attempt = 1
max_retries = 3

while attempt <= max_retries:
    print(f"Attempt {attempt}: Calling payment API...")
    attempt += 1

print(f"FAIL: Payment API unreachable after {max_retries} attempts")

#--- Exercise 3: API Response Inspection ---
order_response = {
    "order_id": "ORD-9021",
    "customer": "Rohan",
    "amount": 2499,
    "status": "shipped"
}

print(order_response["customer"])
print(order_response["status"])
print(order_response.get("discount_code","NONE"))

order_response["Verified"] = True

for key, value in order_response.items():
    print(f"{key} -> {value}")

# --- Exercise 4: Scanning API Endpoint Health ---
api_responses = [
    {"endpoint": "/login", "status": 200},
    {"endpoint": "/checkout", "status": 500},
    {"endpoint": "/search", "status": 200},
    {"endpoint": "/profile", "status": 404}
]

failed_endpoints = 0

for item in api_responses:
    if item["status"] != 200:
        print(f"FAIL: {item['endpoint']} returned {item['status']}")
        failed_endpoints += 1


print(f"Total failed endpoints: {failed_endpoints}")    

# --- Exercise 5: AI Agent Confidence Audit ---

agent_logs = [
    {"query_id": "Q1", "confidence": 0.92},
    {"query_id": "Q2", "confidence": 0.45},
    {"query_id": "Q3"},
    {"query_id": "Q4", "confidence": 0.68}
]

flagged = 0 

for log in agent_logs:
    Scores = log.get("confidence",0.0)
    if Scores < 0.70:
        print(f"Review {log['query_id']} low confidence {Scores}")
        flagged += 1
    else:
        print(f"Pass: {log['query_id']} confidence OK: {Scores} ") 

print(f"Total flagged for review: {flagged}")