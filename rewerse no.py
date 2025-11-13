num = 123
s=str(num)
m=0
while num !=0:
    rem = num % 10
    m = m*10+rem
    num = num//10
print(m)

n=s[::-1]
print(n)

    
