#W6A4
#Nhập một dòng gồm các cặp key:value cách nhau bởi dấu cách. Tạo
#dictionary ánh xạ mỗi key -> list các value theo thứ tự xuất hiện. Nếu key
#lặp lại, thêm vào list của key đó. In ra dictionary cuối cùng.
text_input= input()
phan_tu= text_input.split()
dic_rong= {}

for i in phan_tu:
    phan_tu= i.split(":")
    key= phan_tu[0]
    value= phan_tu[1]
    
    if key in dic_rong:
        dic_rong[key].append(value)
    else:
        dic_rong[key]= [value]

print(dic_rong)
