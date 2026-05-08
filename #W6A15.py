#W6A15
#[Lọc dictionary theo giá trị]
#Nhập vào một dictionary có key là chuỗi và value là số nguyên, và một số
#nguyên k ở dòng tiếp theo. Hãy tạo một dictionary mới chỉ chứa các cặp
#key-value từ dictionary ban đầu mà có value lớn hơn k. In ra dictionary mới.
def vlue_lon_hon_k(dic, k):
    new_dic={}
    for key, value in dic.items():
        if value>k:
            new_dic[key]= value
    return new_dic

assert vlue_lon_hon_k({'a': 1, 'b': 2, 'c': 3}, 1) == {'b': 2, 'c': 3}
assert vlue_lon_hon_k({'x': 10, 'y': 20, 'z': 30}, 15) == {'y': 20, 'z': 30}
assert vlue_lon_hon_k({'p': 5, 'q': 10, 'r': 15}, 10) == {'r': 15}
assert vlue_lon_hon_k({'m': 0, 'n': -1, 'o': 1}, 0) == {'o': 1}
assert vlue_lon_hon_k({'a': 5, 'b': 10, 'c': 15}, 20) == {}

print("All test cases passed!")
