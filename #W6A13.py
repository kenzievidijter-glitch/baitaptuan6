#W6A13
#[Đảo ngược key và value của dictionary]
#Nhập vào một dictionary có value là duy nhất (không trùng nhau). Hãy tạo
#một dictionary mới bằng cách đảo ngược key và value của dictionary ban
#đầu. In ra dictionary mới
def dao_nguoc(a):
    b={}
    for i in a:
        b[a[i]]=i
    return b

assert dao_nguoc({'a':1,'b':2,'c':3})=={1:'a',2:'b',3:'c'}
assert dao_nguoc({'x':10,'y':20,'z':30})=={10:'x',20:'y',30:'z'}
assert dao_nguoc({'name':'Alice','age':30,'city':'New York'})=={'Alice':'name',30:'age','New York':'city'}  
assert dao_nguoc({'key1':'value1','key2':'value2','key3':'value3'})=={'value1':'key1','value2':'key2','value3':'key3'}  
assert dao_nguoc({'apple':1,'banana':2,'cherry':3})=={1:'apple',2:'banana',3:'cherry'}

print("All test cases passed!")
