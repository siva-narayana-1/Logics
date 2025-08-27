def check_palindrome(s):
    new_string = "".join(s.lower().split())
    reverse_string = ""
    for i in new_string:
        reverse_string=i+reverse_string
    return new_string == reverse_string
input = "Race car"
output = check_palindrome(input)
print(output)