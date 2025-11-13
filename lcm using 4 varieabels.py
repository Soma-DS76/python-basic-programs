
# lcm for 4 digits

num1 = 4
num2 = 6
num3 = 10
num4 = 20
Lcm = max(num1,num2,num3,num4)
while True:
    if Lcm % num1 == 0 and Lcm % num2 ==0 and Lcm % num3 ==0 and Lcm % num4 ==0:
      print(Lcm)
      break
    Lcm+=1
    
