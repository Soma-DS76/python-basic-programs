num = 143
sum =0
copy =num
while num != 0:
    rem = num % 10
    for val in range (1,rem + 1):
        fact = 1
        fact = fact * val
        sum=sum+fact
        num//=10
if copy  == sum:
    print ('strong no')
else:
    print ('not a strong no')
        
    
