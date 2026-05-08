#W6A2
#Nhập một dòng số nguyên. 
# In ra list tổng tích lũy (phần tử i là tổng từ đầu tới vị trí i), 
# giữ nguyên thứ tự các phần tử.
def tong_tich_luy(lst):
    result=[]
    tong=0
    for i in lst:
        tong+=i
        result.append(tong)
    return result
if __name__ == "__main__":
    lst= list(map(int, input().split()))
    print(tong_tich_luy(lst))
    