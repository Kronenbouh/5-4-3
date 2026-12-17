from random import randint
import string

def quotGen(N, p, d_num, d_denom):
    # generate a random quotient with following procedure
    # pick a random positive integer of max absolute value N (0, 1 excluded)
    # pick a random positive integer between (2, p)
    # randomly select the number of decimals for denominator between (1, d_denom)
    # randomly select the number of decimals for numerator between (1, d_num)
    # output the constructed quotient with N*p as numerator and N as denominator
    denom = randint(2, N)
    num = denom*randint(3, 2*p)/2
    denom *= pow(10,-randint(0, d_denom))
    num *= pow(10,-randint(0, d_num))
    res = ""
    return(
        [str(num).replace('.', ',') + r" \div " + str(denom).replace('.', ',')
        , str(denom/num).replace('.',',')] )

def exQuotGen(N, p, d_num, d_denom, n):
    #generate n quotient with parameters N, p, d_num, d_denom with quotGen func
    for i in range(n):
        if(i<p-1):
            print(string.ascii_uppercase[i] + " = "
            + quotGen(N, p, d_num, d_denom)[0] + r" \qquad")
        else:
            print(string.ascii_uppercase[i] + " = "
            + quotGen(N, p, d_num, d_denom)[0])
    for i in range(n):
        if(i<p-1):
            print(string.ascii_uppercase[i] + " = "
            + quotGen(N, p, d_num, d_denom)[1] + r" \qquad")
        else:
            print(string.ascii_uppercase[i] + " = "
            + quotGen(N, p, d_num, d_denom)[1])
