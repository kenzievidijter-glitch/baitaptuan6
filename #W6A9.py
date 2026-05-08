#W6A9
#Viết chương trình nhập vào hai dictionary. Sau đó gộp lại thành một
#dictionary mới trong đó nếu một key xuất hiện trong cả hai dict, giá trị sẽ
#được cộng lại, nếu chỉ có trong một dict thì giữ nguyên. In ra dictionary mới
#theo thứ tự từ điển tăng dần của key. 
def gop_dict(dict1, dict2):
    dict3= {}
    for key in dict1:
        if key in dict2:
            dict3[key]= dict1[key]+ dict2[key]
        else:
            dict3[key]= dict1[key]
    for key in dict2:
        if key not in dict1:
            dict3[key]= dict2[key]
    return dict3
assert gop_dict({'a': 1, 'b': 2}, {'b': 3, 'c': 4}) == {'a': 1, 'b': 5, 'c': 4}
assert gop_dict({'x': 10, 'y': 20}, {'y': 30, 'z': 40}) == {'x': 10, 'y': 50, 'z': 40}
assert gop_dict({}, {'a': 1, 'b': 2}) == {'a': 1, 'b': 2}
assert gop_dict({'a': 1, 'b': 2}, {}) == {'a': 1, 'b': 2}
assert gop_dict({'a': 1, 'b': 2}, {'a': 3, 'b': 4}) == {'a': 4, 'b': 6}

print("All test cases passed!")
