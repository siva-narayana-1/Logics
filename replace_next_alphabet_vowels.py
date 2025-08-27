def vowel_next_alpha(s):
    vowels = "AEIOUaeiou"
    new_string = ""
    for i in s:
        if i in vowels:
            new_string+=(chr(ord(i)+1))
        else:
            new_string+=i
    return new_string
input = "apple"
output = vowel_next_alpha(input)
print(output)