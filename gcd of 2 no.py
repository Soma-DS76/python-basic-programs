n1=12
n2=6
n3=2
if n1 > n2:
    gcd = n1
else:
    gcd = n2
    if n2 > n3:
        gcd=n3
while gcd > 0 :
    if gcd % n1 == 0 and gcd % n2 == 0 and gcd % n3==0:
        print(gcd)
        break
    gcd -=1


