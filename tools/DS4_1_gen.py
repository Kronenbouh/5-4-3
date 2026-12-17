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

def quotGen(N,t=0):
    # paramater N for max absolute value of factors
    # paramater t for type of display, 0 (default) for dfrac, 1 for div type
    equa = ""
    if(t==0):
        equa += "\\dfrac{" + str(randint0(N)) + "}{" + str(randint0(N)) + "}"
    else:
        equa += str(randint0(N)) + "\\div" + str(randint0(N))
    return(equa)

def exEqGen(n, N, t, p):
    # parameters n, N, t to be inputed in eqGen
    # paramater p for number of equations
    for i in range(p):
        if(i<p-1):
            print(string.ascii_uppercase[i] + " & =" + eqGen(n,N, t) + r" \\")
        else:
            print(string.ascii_uppercase[i] + " & =" + eqGen(n,N, t))

def exQuotGen(N, t, p, rsign=0):
    # parameter N, t to be inputed in quotGen
    # parameter p for number of quotients
    # parameter rsign=1 to randomly generate sign for each quotient
    if(rsign==0):
        for i in range(p):
            if(i<p-1):
                print(string.ascii_uppercase[i] + " =" + quotGen(N, t) + r" \qquad")
            else:
                print(string.ascii_uppercase[i] + " =" + quotGen(N, t))
    else:
        for i in range(p):
            tmp = randint(0,1)
            if(tmp ==0):
                sign = ""
            else:
                sign = "-"
            if(i<p-1):
                print(string.ascii_uppercase[i] + " =" + sign + quotGen(N, t)
                + r" \qquad")
            else:
                print(string.ascii_uppercase[i] + " =" + sign + quotGen(N, t))

def decQuotGen(N, q, t=0):
    # function to generate division with decimal numbers
    # parameter N for maximum absolute value of factors
    # parameter q for number of decimals
    # parameter t for display style, t=0 (default) for dfrac, 1 for div
    equa = ""
    if(t==0):
        equa += r"\dfrac{" + str(randint0(0,N)/pow(10,q))+ r"}{" + str(randint0(0,N)/pow(10,q)) + "}"
    else:
        equa += str(randint0(0,N)/pow(10,q)) + r"\div" + str(randint0(0,N)/pow(10,q))
    return(equa)

def exDecQuotGen(N, q, t, p):
    # parameter N, t to be inputed in quotGen
    # parameter p for number of quotients
    for i in range(p):
        if(i<p-1):
            print(string.ascii_uppercase[i] + " & =" + decQuotGen(N, q, t)
            + r" \qquad")
        else:
            print(string.ascii_uppercase[i] + " & =" + decQuotGen(N, q, t))