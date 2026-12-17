from random import randint, choice
from string import ascii_uppercase

def randint0(N):
    # symetric version of randint not generating zeros
    sign = randint(0,1)
    res = randint(1,N)
    if(sign==0):
        return(res)
    else:
        return(res*(-1))

def genExFrac(n, N, D):
    # Generate n simple fractions to be sorted
    # Each numerator is chosen between 1 and N
    # Each Denominator is chosen between 2 and D
    # sign of each fraction is fairly chosen at random
    print(r'\begin{align*}')
    for i in range(n-1):
        n = randint(1,N)
        d = randint(2,D)
        sign = r''
        if(randint(0,1)==0):
            sign = r'-'
        print(ascii_uppercase[i] + " & = " + sign +  r'\dfrac{' + str(n) + r'}{' + str(d) + r'} & ')
        sign = r''
    if(randint(0,1)==0):
        sign = r'-'
    print(ascii_uppercase[n-1] + " & = " + sign + r'\dfrac{' + str(n) + r'}{' + str(d) + r'}')
    print(r'\end{align*}')


def sumFracGen(N,D, t=0, p=2):
    # Generate a sum of two fractions
    # N for max value of numerator chosen at random between 1 and N
    # D for max value of denominator, chosen at random between 2 and D
    # median sign +/- is chosen at random (fairly)
    # if optional argument t is set at 1, then only one denominator is chosen at random
    # the second one is a multiple of the first one
    # if optional argument t is set at 2, then the second denominator is chosen
    # so not to be a multiple of the first one
    # optional argument p must be set if t=1, the multiplying factors for the two denominators
    # is chosen at random between 2 and p
    n1 = randint(1,N)
    n2 = randint(1,N)
    d1 = randint(2,D)
    sign = r'+'
    if(randint(0,1)==0):
        sign = r'-'
    res = ''
    if(t==1):
        d2 = randint(2,p)*d1
    elif(t==2):
        val = tuple(set(range(2, D+1)) - {d1})
        d2 = choice(val)

    else:
        d2 = randint(2,D)
    res += r'\dfrac{' + str(n1) + r'}{' + str(d1) + r'}' + sign + r'\dfrac{' + str(n2) + r'}{' + str(d2) + r'}'
    return(res)

def exSumFracGen(n, N, D, t=0, p=2):
    # Generate n sum of two fractions with sumFracGen function
    # N for max value of numerator and denominator, chosen at random between 1 and N
    # or 2 and N for denominator
    # median sign +/- is chosen at random (fairly)
    # if optional argument t is set at 1, then only one denominator is chosen at random
    # the second one is a multiple of the first one
    # optional argument p must be set if t=1, the multiplying factors for the two denominators
    # is chosen at random between 2 and p
    for i in range(n-1):
        print(ascii_uppercase[i] + " & = " + sumFracGen(N,D, t,p) + r' \\')
    print(ascii_uppercase[n-1] + " & = " + sumFracGen(N, D, t,p))