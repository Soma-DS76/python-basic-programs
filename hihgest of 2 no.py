def high(v1,v2):

    if v1 == 0 and v2 == 0:

        return 'Enter valied no'

    else:
        if v1 > v2:
            return  v1, ' v1 is highest'

        else:
            
            return  v2, ' v2 is highest'

v1 = int(input(' Enter the no :'))
v2 = int(input(' Enter the no :'))

print( high (v1,v2))
