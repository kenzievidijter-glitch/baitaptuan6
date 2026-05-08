#W6A6
#Viết chương trình nhập vào một danh sách các số nguyên, sau đó in ra tổng 
#các số trong list đó
def tong_list(lst):
    tong=0
    for i in lst:
        tong+=i
    return tong
lst= list(map(int, input().split()))
print(tong_list(lst))