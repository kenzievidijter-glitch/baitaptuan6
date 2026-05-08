#W6A5
#Nhập một list số nguyên, In ra dictionary {'positives': ..., 'negatives': ...,
#'zeros': ...} (đếm số >0, <0, =0)
def count_numbers(lst):
    result = {'positives': 0, 'negatives': 0, 'zeros': 0}
    for num in lst:
        if num > 0:
            result['positives'] += 1
        elif num < 0:
            result['negatives'] += 1
        else:
            result['zeros'] += 1
    return result

assert count_numbers([1, -2, 0, 3, -4]) == {'positives': 2, 'negatives': 2, 'zeros': 1}
assert count_numbers([0, 0, 0]) == {'positives': 0, 'negatives': 0, 'zeros': 3}
assert count_numbers([-1, -2, -3]) == {'positives': 0, 'negatives': 3, 'zeros': 0}
assert count_numbers([1, 2, 3]) == {'positives': 3, 'negatives': 0, 'zeros': 0}

print("All test cases passed!")