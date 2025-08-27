def rotate_string(s, k):
    if k > len(s):
        k = k%len(s)
    new_string = s[-k:]+s[:-k]
    return new_string
input = "hello"
k = 2
output = rotate_string(input,k)
print(output)