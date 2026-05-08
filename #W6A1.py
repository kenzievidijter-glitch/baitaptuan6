#W6A1
#Nhập vào một dòng gồm các số nguyên. Hãy loại bỏ phần tử trùng nhưng
#giữ nguyên thứ tự xuất hiện đầu tiên, rồi in ra list kết quả.
#Yêu cầu in ra đúng dạng list Python, ví dụ [1, 2, 3]
def loai_bo_trung():
    lst= input().split()
    result= []
    seen= set()
    for i in lst:
        if i not in seen:
            result.append(int(i))
            seen.add(i)
    print(result)
loai_bo_trung()
