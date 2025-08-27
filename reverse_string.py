# Reverse a string without using slicing.
def reverse(s):
    new_string = ""
    for i in s:
        new_string = i + new_string
    return new_string
input = "hello"
output = reverse(input)
print(output)