def duplicate_remove(l1):
    update_list = []
    for i in l1:
        if i not in update_list:
            update_list.append(i)
    return update_list
input = [1, 2, 3, 2, 4, 1, 5]
output = duplicate_remove(input)
print(output)
