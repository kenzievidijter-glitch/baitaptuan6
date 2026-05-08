#W6A14 
# [Giao của hai danh sách]
#Nhập vào hai dòng, mỗi dòng là một danh sách các số nguyên. Hãy tìm các
#phần tử chung (giao) của hai danh sách này và in ra một list mới chứa các
#phần tử chung đó, không trùng lặp.
def giao_danh_sach(list1, list2):
    set2= set(list2)
    giao= set()
    for i in list1:
        if i in set2:
            giao.add(i)
    
    return list(giao)

assert giao_danh_sach([1, 2, 3], [3, 4, 5]) == [3]
assert giao_danh_sach([1, 2, 2, 3], [2, 3, 4]) == [2, 3]
assert giao_danh_sach([1, 2, 3], [4, 5, 6]) == []  

print("All test cases passed!")