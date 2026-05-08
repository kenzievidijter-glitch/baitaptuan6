#W6A11
#[Tách số chẵn và lẻ từ tuple]
#Nhập vào một tuple chứa các số nguyên. Hãy tạo ra hai tuple mới: một chứa
#tất cả các số chẵn và một chứa tất cả các số lẻ từ tuple ban đầu, giữ nguyên
#thứ tự tương đối. In ra hai tuple này trên hai dòng riêng biệt.
tup= tuple(map(int, input().split()))
tup_chan= []
tup_le= []
for i in tup:
    if i%2==0:
        tup_chan.append(i)
    else:
        tup_le.append(i)
print(tuple(tup_chan))
print(tuple(tup_le))
