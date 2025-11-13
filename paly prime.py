num = 12
for val in range (2,num//2+1):
    if num % val == 0:
        print ('not a paly prime')
        break
else:
    rev = 0
    temp = num
    while num != 0:
        rev = rev * 10+(num % 10)
        num //= 10
    if rev == temp:
        print('paly prime')
    else:
        print ('not a play prime')
