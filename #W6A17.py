#W6A17
#Nhập vào mảng vuông 2 chiều n hàng, n cột, in ra đường chéo chính
#và đường chéo phụ của mảng
n= int(input())
ma_tran=[]
for i in range(n):
    a= list(map(int, input().split()))
    ma_tran.append(a)

for i in range(n):
    print(f"{ma_tran[i][i]}", end="")
print()
for i in range(n):    
    print(f"{ma_tran[i][n-1-i]}", end="")
print()
