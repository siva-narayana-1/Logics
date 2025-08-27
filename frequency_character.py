def frequency_character(s):
    frequency_char = {}
    for i in s:
        frequency_char[i] = frequency_char.get(i,0)+1
    return frequency_char
input = "banana"
output = frequency_character(input)
print(output)