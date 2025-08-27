# Count how many vowels are in a string.
def count_vowels(s):
    vowels = "AEIOUaeiou"
    count = 0
    for i in s:
        if i in vowels:
            count+=1
    return count
input = "programming is cool"
output = count_vowels(input)
print(output)