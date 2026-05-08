#W6A18
#Nhập vào mảng n hàng, m cột số nguyên và số nguyên k (n, m, k nhập trên ̣
#cùng một dòng, cách nhau dấu cách). Tính và in ra tổng các phần tử trên cột k (hàng k)
n,m,k= map(int,input().split())
ma_tran=[]
for i in range(n):
    hang= list(map(int, input().split()))
    ma_tran.append(hang)

tong_hang_k=0
tong_cot_k=0

for i in range(n):
    for j in range (m):
        if j==k-1:
            tong_cot_k+=ma_tran[i][j]

print(sum(ma_tran[k-1]))
print(tong_cot_k)
