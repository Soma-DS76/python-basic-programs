def highest (v1,v2,v3,v4):
    if v1==0 and v2==0 and v3==0 and v4==0 :
        return "Enther Valied no "
    else:
        if (v1 > v2) and (v1 > v3) and  (v1 > v4):
            return (f'{v1} v1 is highest')
        elif (v2 > v3) and (v2 > v4):
            return ( f'{v2} v2 is highest')
        elif (v3 > v4) :
            return (f'{v3} v3 is highest')
        else :
            return (f'{v4} v4 is highest')
        
v1 = int(input(' Enter the no :'))
v2 = int(input(' Enter the no :'))
v3 = int(input(' Enter the no :'))
v4 = int(input(' Enter the no :'))

print(highest(v1,v2,v3,v4))

