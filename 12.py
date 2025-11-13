num1 = 7
num2 = 6
lcm = 0
if num1 > num2:
    lcm = num1
    print (num1)
    
else:
    lcm = num2
    for val in range (lcm , num1 * num2 + 1):
        if val % num1 == 0 and val % num2 == 0:
            print (val)
            break
