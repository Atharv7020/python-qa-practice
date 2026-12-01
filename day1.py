# --- Exercise 1: Test Case Summary Log ---
test_id = "TC_101"
module = "Login"
status = "PASSED"
execution_time = 1.45

print(f"[{test_id}] Module: {module} | Status: {status} | Time: {execution_time}s")

# --- Exercise 2: Cleaning Messy UI Text ---

raw_status = "   order_confirmed   "
clean_version = raw_status.strip().replace("_"," ").title()
print(clean_version)

# --- Exercise 3: URL & Endpoint Builder ---

base_url = "https://api.example.com"
version = "v2"
endpoint = "users/profile"

full_url = f"{base_url}/{version}/{endpoint}"
print(full_url)

check_test = full_url.startswith("https://")
print(check_test)  

# --- Exercise 4: Price Comparison Assertion ---

ui_price = "$1,250.50"
expected_price = 1250.50

new_price = ui_price.replace("$", "").replace(",","")
cleaned_string= float(new_price)
print(cleaned_string == expected_price)

# --- Exercise 4: Price Comparison Assertion ---

error_msg = "ERROR-404: Resource not found on server"
part = error_msg.split(":")
first_part = part[0]
next_part = first_part.split("-")
final_part=next_part[1]
print(final_part)