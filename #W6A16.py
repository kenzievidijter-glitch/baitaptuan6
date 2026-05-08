#W6A16
#Nhập vào mảng n hàng, m cột số nguyên. In lại mảng ra màn hình như ma trận 
#hai chiều, định dạng mỗi phần tử 4 vị trí căn phải
n,m= map(int, input().split())
ma_tran= []
for i in range(n):
    hang= list(map(int, input().split()))
    ma_tran.append(hang)
for hang in ma_tran:
    for phan_tu in hang:
        print(f"{phan_tu:4d}", end="")
    print()

