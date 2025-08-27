def sorting(a):
    s = list(a)
    for i in range(len(s)):
        for j in range(0, len(s)-i-1):
            if s[j] > s[j+1]:
                s[j],s[j+1] = s[j+1], s[j]
    s = ''.join(s)
    return s
def anagram_strings(s1,s2):
    s1 = sorting(s1)
    s2 = sorting(s2)
    return s1 == s2
s1 = "listen"
s2 = "silent"
output = anagram_strings(s1,s2)
print(output)
