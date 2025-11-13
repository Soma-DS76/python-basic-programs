num = 145
for val in range (2,num//2+1):
    if num % val == 0:
        print ('not a EMIRP')
        break
else:
    rev = 0
    temp = num
    while num != 0:
        rev = rev * 10+(num % 10)
        num //= 10
    if temp != rev:
        for val in range (2,rev//2+1):
            if rev % 2 == 0:
                print('NOT EMTRP')
                break
        else:
            print ('EMIRP')
    else:
       print('not EMIRP')
