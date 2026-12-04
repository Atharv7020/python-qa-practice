# HackerRank Practice - Set 3: Strings, Sets, and Exception Handling
def split_and_join(line):
    """Split a string on spaces and join the words with hyphens."""
    separation =  line.split(" ")
    new_string = "-".join(separation)
    return new_string


def distinct_average(nums):
    """Return the average of unique numbers in a list, rounded to 2 decimal places."""
    unique_numbers = set(nums)
    average = sum(unique_numbers) / len(unique_numbers)
    return round(average, 2)


def find_runner_up(nums):
    """Return the second-highest unique number from a list of scores."""
    no_duplicates = set(nums)
    new = max(no_duplicates)
    no_duplicates.remove(new)
    return max(no_duplicates)


def safe_divide(a,b):
    """Convert two string inputs to integers and divide them, handling invalid inputs."""
    try:
        divide = int(a) / int(b)
        return divide
    except ZeroDivisionError:
            return "Error: cannot divide by Zero"
    except ValueError:
            return "Error: Invalid number"

            
print(split_and_join("this is a string"))

numbers = [10, 20, 20, 30, 10]
print(distinct_average(numbers))


nos = [10, 40, 20, 40, 30]
print(find_runner_up(nos))

print(safe_divide("11", "2"))
print(safe_divide("10", "0"))
print(safe_divide("10", "abc"))