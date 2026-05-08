#W6A12
#[Tìm phần tử xuất hiện nhiều nhất]
#Nhập vào một list các số nguyên. Hãy tìm số xuất hiện nhiều lần nhất trong
#list. Nếu có nhiều số cùng có số lần xuất hiện nhiều nhất, hãy in ra số nhỏ
#nhất trong số đó
def xuat_hien_nhieu(lst):
    dem_tan_suat= {}
    for i in lst:
        if i in dem_tan_suat:
            dem_tan_suat[i] += 1
        else:
            dem_tan_suat[i] = 1
    max_tan_suat = max(dem_tan_suat.values())

    cac_so_nhieu_nhat= []
    for so, so_lan in dem_tan_suat.items():
        if so_lan== max_tan_suat:
            cac_so_nhieu_nhat.append(so)

    return min(cac_so_nhieu_nhat)

assert(xuat_hien_nhieu([1, 2, 3, 2, 4, 1, 1]) == 1)
assert(xuat_hien_nhieu([5, 5, 6, 6, 7]) == 5)
assert(xuat_hien_nhieu([10, 20, 20, 30, 30, 10]) == 10)
assert(xuat_hien_nhieu([1, 1, 2, 2, 3, 3]) == 1)
assert(xuat_hien_nhieu([4, 4, 5, 5, 6]) == 4)

print("All test cases passed!")