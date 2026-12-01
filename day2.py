# --- Exercise 1: Test Suite List ---

test_cases = ["Login", "Search", "Checkout"]

test_cases.append("Logout")

print(test_cases[0])
print(test_cases[-1])
print(len(test_cases))
print("Payment" in test_cases)

# --- Exercise 2: Locked Status Code Check ---

valid_status_codes = (200, 201, 204)
api_response = 500

if api_response in valid_status_codes:
    print("PASS: API returned valid status")

else:
    print(f"FAIL: Unexpected status {api_response}")


# --- Exercise 3: Locked Status Code Check ---

response_time = 3.1  # in seconds

if response_time < 1.0:
    print("PASS: Fast response")

elif response_time <= 3.0:
    print("WARNING: Slow response")

else:
    print("FAIL: SLA breached")    


# --- Exercise 4: Multi-Rule Validation ---

credit_score = 720
dti_ratio = 45
is_employed = True

if credit_score >= 700 and dti_ratio<=40 and is_employed:
    print("APPROVED: Auto-underwriting passed")

elif credit_score>=620 and is_employed:
    print("MANUAL REVIEW: Escalate to underwriter")

else:
    print("REJECTED: Eligibility criteria not met")    

# --- Exercise 5: Loan Batch Sanity Check ---

loan_amounts = [250000, 480000, 820000, 310000, 0]
conforming_limit = 766550

lowest_loan = min(loan_amounts)
highest_loan = max(loan_amounts)

if lowest_loan <= 0:
    print("FAIL: Invalid loan amount detected")
elif highest_loan > conforming_limit:
    print(f"WARNING: Batch contains Jumbo loan {highest_loan}")    
else:
    print("PASS: All loans within conforming limit")