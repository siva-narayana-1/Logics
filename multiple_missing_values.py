def missing_values_multiple(l1):
    l1_set = set(l1)
    missing_values = []
    for i in range(min(l1), max(l1)):
        if i not in l1_set:
            missing_values.append(i)
    return missing_values
input = [1, 2, 4, 6]
output = missing_values_multiple(input)
print(output)
