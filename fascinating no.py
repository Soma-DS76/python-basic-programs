num = 192
res = str(num*1)+str(num*2)+str(num*3)
for val in range (1,10):
    if str(val) not in res:
        print ('not fascinating no')
        break
else:
    print('fascinating no')


# using while loop

num = 192
res = str(num*1)+str(num*2)+str(num*3)
val = 1
while val < 10:
    if str(val) not in res:
        print ('not fascinating no')
        break
    val += 1
else:
    print('fascinating no')

    
def face(num):
    if num == 0: 
        return 0
    return  b == sorted(list(res(num)))
                
def res(num):
    if num == 0:
        return 0
    return str(num*1)+str(num*2)+str(num*3)

num =192
b=['1','2','3','4','5','6','7','8','9']
print('fascinating_no'if face(num) else 'not',face(num), res(num),)
# print((b))
# print(sorted(list(res(num))))