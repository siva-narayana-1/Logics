def missing_value_list(l1):
    n = max(l1)
    except_sum = n*(n+1)//2
    actual_sum = 0
    for i in l1:
        actual_sum+=i
    missing_value = except_sum - actual_sum
    return missing_value
l1 = [1, 2, 4, 5]
output = missing_value_list(l1)
print(output)
