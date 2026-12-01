import json
# --- Exercise 1: Safe JSON Loader ---


def safe_load_json(filepath, default=None):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return default

    except json.JSONDecodeError:
        return default


# Create one valid file and one corrupted file for testing
with open("valid_test.json", "w", encoding="utf-8") as file:
    json.dump({"env": "qa", "retries": 3}, file)

with open("corrupted_test.json", "w", encoding="utf-8") as file:
    file.write("{this is not valid json")

valid_data = safe_load_json("valid_test.json", default={})
assert valid_data["env"] == "qa" and valid_data["retries"] == 3

missing_data = safe_load_json("no_such_file.json", default=[])
assert missing_data == []

bad_data = safe_load_json("corrupted_test.json", default={})
assert bad_data == {}

print("EXERCISE 1 PASSED")

# --- Exercise 2: Safe Loop Parsing ---


def parse_valid_latencies(raw_values):
    valid_latencies = []
    invalid_count = 0

    for value in raw_values:
        try:
            valid_latencies.append(int(value))
        except(ValueError, TypeError):
            invalid_count+= 1

    return{
        "valid": valid_latencies,
        "invalid_count": invalid_count
    }


raw_latencies = ["120", 340, "N/A", None, "450", "timeout"]

result = parse_valid_latencies(raw_latencies)
print(result)

assert result["valid"] == [120, 340, 450]
assert result["invalid_count"] == 3

print("Exercise 2 passed")