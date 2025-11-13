num1 =  6
num2 = 12
if num1>num2:
    Lcm = num1
    print(False)
else:
    Lcm = num2

    while True :
        if Lcm % num1 ==0 and Lcm % num2 ==0:
            print(Lcm)
            break
        Lcm+=1


# using for loop

num1 = 1
num2 = 2
if num1 > num2:
    lcm = num1
else:
    lcm = num2
    for val in range (lcm, num1 * num2 +1):
        if val % num1 == 0 and val % num2 == 0:
            print (val)
            break

# lcm for 4 digits

num1 = 4
num2 = 6
num3 = 10
num4 = 20
Lcm = max(num1,num2,num3,num4)
while True:
    if Lcm % num1 ==0 and Lcm % num2 ==0 and Lcm % num3 ==0 and Lcm % num4 ==0:
        print(Lcm)
        break
    Lcm+=1
        
        
    
    


        
