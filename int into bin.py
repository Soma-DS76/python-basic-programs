# int to bin

#num = 12
#sum = 0
#place = 1
#while num != 0:
  #rem = num % 2
  #sum +=(rem * place)
  #place = place* 10
  #num = num//2
#print(sum)




# bin to int program

#bin = 1101
#sum = 0
#power = 0
#while bin != 0:
    #rem = bin % 10
    #sum=sum+rem*(2**power)
    #bin//=10
    #power = power +1 
#print(sum)

#convert to the bin to int whithout using exponesiol

bin=1101
total = 0
power = 1
while bin != 0:
    rem = bin % 10
    total = total + (rem*power)
    power *= 2
    bin //= 2
print(total)
    
    



   
    
