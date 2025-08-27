def second_largest(l1):
    first, second = float('-inf'), float('-inf')
    for i in l1:
        if i > first and i!=first:
            second = first
            first = i
        elif i < first and i > second:
            second = i
    return second
l1 =[10, 5, 8, 20, 15]
output = second_largest(l1)
print(output)