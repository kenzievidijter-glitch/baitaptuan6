#W6A3
#Nhập một tuple số nguyên (một dòng) và số nguyên k (dòng kế). In ra tuple
#sau khi xoay trái k vị trí. (Giữ nguyên thứ tự tương đối sau xoay; không sắp xếp.)
#Ví dụ: Nếu nhập (1, 2, 3, 4, 5) và k = 2 thì in ra (3, 4, 5, 1, 2).
def xoay_trai(tup, k):
    k= k%len(tup)
    return tup[k:]+tup[:k]
tup= tuple(map(int, input().split()))
k = int(input())
print(xoay_trai(tup, k))
