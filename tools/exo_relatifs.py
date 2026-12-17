from random import randint
import string

def randint0(N):
    # symetric version of randint not generating zeros
    sign = randint(0,1)
    res = randint(1,N)
    if(sign==0):
        return(res)
    else:
        return(res*(-1))

def genScient(L, U, p, q):
    # generate a number of the form +- N*10^d
    # N is between L and U
    # d is between p and q
    if(randint(0,1)==0):
        return(randint(L,U)*pow(10,randint(p,q)))
    else:
        return(-randint(L,U)*pow(10,randint(p,q)))

def genExoScient(n, L, U, p, q):
    # generate n numbers of the form +- N*10^d
    # N is between L and U
    # d is between p and q
    # latex formated
    for i in range(n-1):
        print(string.ascii_uppercase[i] + " & = "
        + '{:,}'.format(genScient(L, U, p, q)).replace(',', '~') + r" \\")
    print(string.ascii_uppercase[n-1] + " & = " + '{:,}'.format(genScient(L, U, p, q)).replace(',', '~'))

def genSmall(L,U,p,q):
    # generate a number of the form +- N*10^(-d)
    # N is between L and U
    # d is between p and q
    if(randint(0,1)==0):
        return(randint(L,U)*pow(10,-randint(p,q)))
    else:
        return(-randint(L,U)*pow(10,-randint(p,q)))

def genExoSmall(n,L,U,p,q):
    # generate n numbers of the form +- N*10^(-d)
    # N is between L and U
    # d is between p and q
    # latex formated
    for i in range(n-1):
        print(string.ascii_uppercase[i] + " & = "
        + '{:.15f}'.format(genSmall(L, U, p, q)).replace('.', ',') + r" \\")
    print(string.ascii_uppercase[n-1] + " & = " + '{:.20f}'.format(genSmall(L, U, p, q)).replace('.', ','))


def genPow(L, U, p, q):
    # generate a number of the form N*N*...*N, d times
    # N is between L and U
    # d is between p and q
    # probability that the number is negative is 1/4
    res  = ''
    d = randint(p,q)
    N = str(randint(L,U))
    if(randint(0,3)==0):
        N = r'(-' + N + r')'
    for i in range(d-1):
        res += N + r' \times '
    res += N
    return(res)

def genExPow(n, L, U, p, q):
    # generate n numbers of the form N*N*...*N, d times
    # N is between L and U
    # d is between p and q
    # 1/4 of the numbers are negative
    # latex formated
    for i in range(n-1):
        if(i%2==0):
            print(string.ascii_uppercase[i] + " & = " + genPow(L,U,p,q) + r" &")
        else:
            print(string.ascii_uppercase[i] + " & = " + genPow(L,U,p,q) + r" \\")
    print(string.ascii_uppercase[n-1] + " & = " + genPow(L,U,p,q) + r" \\")

def eqGen(n, N, t=0):
    # parameter n for max number of factors
    # paramater N for max absolute value of factors
    # set t to 0 for sum (default), 1 for product
    equa = ""
    if(t==0):
        symbol = "+"
    else:
        symbol = "\\times"

    for i in range(n):
        tmp = randint0(N)
        if(i==0):
            if(tmp < 0):
                equa += " ("+ str(tmp) +") "
            else:
                equa += " " + str(tmp) + " "
        elif(i<n-1):
            if(tmp < 0):
                equa += symbol + " ("+ str(tmp) +") "
            else:
                equa += symbol + " " + str(tmp) + " "
        else:
            if(tmp < 0):
                equa +=  symbol + " ("+ str(tmp) +")"
            else:
                equa += symbol + " " + str(tmp)
    return(equa)

def bigQuotGen(p, n, N):
    # Generate p large quotients with eqGen for both numerator and denominator
    # parameter n for max number of factors is randomly selected between 1 and n
    # paramater N for max absolute value of factors
    for i in range(p-1):
        print(string.ascii_uppercase[i] + " & = " + r'\dfrac{' + eqGen(n,N, 1)
        + r'}{' + eqGen(n,N, 1) + r"} \\")
    print(string.ascii_uppercase[p-1] + " & = " + r'\dfrac{' + eqGen(n,N, 1)
    + r'}{' + eqGen(n,N, 1) + r"} \\")
