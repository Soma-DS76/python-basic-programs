num= 123
sum = 0
mul = 1
while num != 0:
    rem = num % 10
    sum += rem
    mul = mul*rem
    num//=10
if sum == mul :
    print('spy no')
else:
    print('not spy no')
