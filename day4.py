#--- Exercise 1: Reusable SLA Evaluator ---
def evaluate_sla(response_time):
    if response_time < 1.0:
        return "PASS" 
    elif response_time <= 3.0:
        return "WARNING"
    else:
        return "FAIL"

print(f"0.9 -> {evaluate_sla(0.9)}")
print(f"3.0 -> {evaluate_sla(3.0)}")
print(f"3.1 -> {evaluate_sla(3.1)}")

# --- Exercise 2: Flexible API Status Validator ---

def validate_status(response, expected_status=200):
    actual_status = response.get("status")
    return actual_status == expected_status


res_get = {"endpoint": "/users", "status": 200}      
res_post = {"endpoint": "/orders", "status": 201}    
res_broken = {"endpoint": "/health"}      

print(validate_status(res_get))
print(validate_status(res_post, expected_status=201))
print(validate_status(res_broken))   

# --- Exercise 3: Test Pass Rate Calculator ---

def calculate_pass_rate(results): 
    if len(results) == 0:
        return 0.0
    
    passed = 0
    for result in results:
     if result == "PASS":
      passed += 1

    pass_rate = (passed / len(results)) * 100   
    return round(pass_rate, 2)   

  
   
run_1 = ["PASS", "FAIL", "PASS", "PASS", "FAIL", "PASS"]  
run_2 = ["PASS", "PASS", "PASS"]                           
run_3 = []         

print(calculate_pass_rate(run_1))
print(calculate_pass_rate(run_2))
print(calculate_pass_rate(run_3))

# --- Exercise 4: Reusable AI Agent Audit Helper ---
def get_flagged_queries(logs, threshold=0.70):
   flagged_ids = []

   for log in logs:
      score = log.get("confidence",0.0)
      if score < threshold:
         flagged_ids.append(log["query_id"])
        
   return flagged_ids    

agent_logs = [
    {"query_id": "Q1", "confidence": 0.92},
    {"query_id": "Q2", "confidence": 0.45},
    {"query_id": "Q3"},
    {"query_id": "Q4", "confidence": 0.68},
    {"query_id": "Q5", "confidence": 0.81},
]

print(get_flagged_queries(agent_logs))
print(get_flagged_queries(agent_logs, 0.85))

# --- Exercise 5: Audit Report Builder ---

def generate_audit_report(logs, threshold=0.70):
   flagged = get_flagged_queries(logs, threshold)

   return{
      "total_queries" : len(logs),
      "flagged_count" : len(flagged),
      "flagged_ids" : flagged
    }


report = generate_audit_report(agent_logs)
print(report)

assert report["total_queries"] == 5
assert report["flagged_count"] == 3
assert report["flagged_ids"] == ["Q2", "Q3", "Q4"]
print("ALL ASSERTIONS PASSED")