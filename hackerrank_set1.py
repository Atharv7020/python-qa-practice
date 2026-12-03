# HackerRank Practice - Set 2: Strings, Lists, and Dictionaries

def split_and_join(line):
    words = line.split(" ")   
    return "-".join(words)        


def count_substring(string, sub_string):
    count = 0
    for i in range(len(string)):
        if string[i: i+ len(sub_string)] == sub_string:
            count += 1

    return count


def find_runner_up(scores):
    highest = max(scores)
    remaining = []

    for score in scores:
        if score < highest:
            remaining.append(score)

    return max(remaining)


assert split_and_join("this is a string") == "this-is-a-string"
assert split_and_join("hello world") == "hello-world"
print("SET 1 PASSED")


assert count_substring("ABCDCDC", "CDC") == 2
assert count_substring("banana", "ana") == 2
assert count_substring("hello", "xyz") == 0
print("SET 2 PASSED")


assert find_runner_up([2, 3, 6, 6, 5]) == 5
assert find_runner_up([-10, -2, -5, -2]) == -5
assert find_runner_up([10, 20, 30]) == 20
print("SET 3 PASSED")