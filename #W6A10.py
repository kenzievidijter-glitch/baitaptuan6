#W6A10
#Viết chương trình nhập vào một danh sách các số nguyên, và số nguyên
#dương k. In ra list gồm các cặp số khác nhau có tổng bằng k. Mỗi cặp là
#một tuple, hai số trong tuple có thể giống nhau, thứ tự xuất hiện trong danh
#sách của số thứ nhất nhỏ hơn thứ tự của số thứ hai. Các tuple trong list được
#sắp xếp theo thứ tự tăng dần của phần tử đầu tiên trong tuple

lst= list(map(int, input().split()))
k= int(input())
ket_qua= set()
n= len(lst)

for i in range(n-1):
    for j in range(i+1, n):
        if lst[i]+ lst[j]==k:
            ket_qua.add((lst[i], lst[j]))

ket_qua= sorted(list(ket_qua), key=lambda x: x[0])
print(ket_qua)