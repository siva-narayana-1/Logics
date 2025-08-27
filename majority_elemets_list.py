def majority(l1):
    count_elements = {}
    for i in l1:
        count_elements[i] = count_elements.get(i, 0)+1
    n = len(l1)//2
    for k, v in count_elements.items():
        if v > n:
            return k
input = [3, 3, 4, 2, 3, 3, 3]
output = majority(input)
print(output)