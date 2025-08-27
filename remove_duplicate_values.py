def remove_duplicate_string(s):
    seen = ""
    for i in s:
        if i not in seen:
            seen+=i
    return seen
input = "programming"
output = remove_duplicate_string(input)
print(output)