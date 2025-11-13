num = 434
dup = num 
rev = 0
while num != 0:
    rem = num % 10
    rev= rev*10 + rem
    num //=10
if dup == rev :
    print ('palindrom', rev)
else:
    print('not palindrom',rev)

