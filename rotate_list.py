def rotate_list(l1, k):
    if k > len(l1):
        k = k%len(l1)
    updated_list = l1[-k:]+l1[:-k]
    return updated_list
l1 = [1, 2, 3, 4, 5]
k = 2
output = rotate_list(l1,k)
print(output)