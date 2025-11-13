def factorial(num,val=1,fact=1):
    if num > 0 :
        while val != num + 1:
            fact = fact*val
            val+=1
        return fact
    else:
        return 'not possible'
    
num = 7
print(factorial(num,val=1,fact=1))

# num = 7  
# fact = 1
# while num >0:
#     fact = fact * num
#     num-=1
# print( fact )

