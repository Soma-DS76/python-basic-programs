def high(v1,v2,v3,v4):

    if v1 == 0 and v2 == 0 and v3 == 0 and v4 == 0:

        return 'Enter valied no'

    else:
        if v1 > v2:
            if v1 > v3 :
                if v1 > v4 :
                   return  v1, ' v1 is highest'

                else:
                    return  v4, ' v4 is highest'
            else:
                return  v3, ' v3 is highest'
        else:
            if v2 > v3:
                if v2 > v4:
                   return  v2, ' v2 is highest'
            
            else:
                if v3 > v4:
                    return v3, ' v3 is highest'
                else:
                    return v4, ' v4 is highest'
                

v1 = int(input(' Enter the no :'))
v2 = int(input(' Enter the no :'))
v3 = int(input(' Enter the no :'))
v4 = int(input(' Enter the no :'))

print(high(v1,v2,v3,v4))
