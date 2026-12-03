# HackerRank Practice - Set 2: Strings, Lists, and Dictionaries

def swap_case(text):
    result = ""
    for i in range(len(text)):
        if text[i].isupper():
            result += text[i].lower()
        elif text[i].islower():    
            result += text[i].upper()
        else:
            result += text[i]

    return result

def mutate_string(text, position, letter):

    chars = list(text)
    chars[position] = letter
    result = "".join(chars)
    return result

def get_average(student_marks, query_name):
    scores = student_marks[query_name]
    average = sum(scores) / len(scores)

    return f"{average:.2f}"

word="Hello World!"
print(swap_case(word))
print(mutate_string("hello", 0, "H"))

marks = {
    "Krishna": [67, 68, 69],
    "Arjun": [70, 98, 63],
    "Malika": [52, 56, 60]
}

print(get_average(marks, "Malika"))  
print(get_average(marks, "Arjun"))
