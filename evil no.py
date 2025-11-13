# if the binary no as having even no of one's(1) then it is colled Evil no otherwise is odious
num = 13
count = 0
while num != 0:
    rem = num % 2
    if rem == 1:
        count +=1
    num //=2
if count % 2 == 0:
    print('Evil')
else:
    print('Odious')