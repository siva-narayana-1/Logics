def first_non_repeating(s):
    s1 = {}
    for i in s:
        s1[i] = s1.get(i,0)+1
    for k,v in s1.items():
        if v == 1:
            return k
    return "No non repeating"
input = "swiss"
output = first_non_repeating(input)
print(output)