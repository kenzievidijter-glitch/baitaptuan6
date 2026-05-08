#W6A8
#Viết chương trình nhập vào một list các chuỗi, sau đó đếm số lần xuất hiện của từng chuỗi 
#và lưu vào dictionary.
lst= list(input().split())
dict={}
dem=0
for i in lst:
    if i in dict:
        dict[i]+=1
        dem+=1
    else:
        dict[i]=1
        dem=0
print(dict)
print(dem)
