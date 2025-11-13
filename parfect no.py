num = 6
sum = 0
val = 1
for val in range (1,num//2+1):
    if num % val == 0:
        sum += val
if num == sum :
    print('perfact no',val)
else:
    print('not perfact no',sum)