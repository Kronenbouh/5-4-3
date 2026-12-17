from random import randint

def propGen(N,t=0):
    # this function generate 3 positive integer of max absolute value N
    # if t=0 those integers are then transformed in decimal numbers with one decimal
    # thus, the function generates three decimal numbers of max absolute value N/10
    # else, the integers are kept
    # the ouptput is formated in tex in in a tabular with one value left unknown
    # the output is used for proportionnality type exercise
    # the posisition of the unknow value is chosen at random
    tmp1=randint(1,N)
    tmp2=randint(1,N)
    tmp3=randint(1,N)
    if(t==0):
        v1 = str(tmp1/10).replace('.', ',')
        v2 = str(tmp2/10).replace('.', ',')
        v3 = str(tmp3/10).replace('.', ',')
    else:
        v1 = str(tmp1)
        v2 = str(tmp2)
        v3 = str(tmp3)
    pos = randint(0,3)
    res = v1 + v2
    if(pos==0):
        print(r'\begin{tabular}{|c|c|}')
        print(r'\hline')
        print(r' $x$ & ' + v1 + r' \\')
        print(r'\hline')
        print(v2 + ' & ' + v3 + r' \\')
        print(r'\hline')
        print(r'\end{tabular}')
    elif(pos==1):
        print(r'\begin{tabular}{|c|c|}')
        print(r'\hline')
        print(v1 + r' & $x$ \\')
        print(r'\hline')
        print(v2 + ' & ' + v3 + r' \\')
        print(r'\hline')
        print(r'\end{tabular}')
    elif(pos==2):
        print(r'\begin{tabular}{|c|c|}')
        print(r'\hline')
        print(v1 + ' & ' + v2 + r' \\')
        print(r'\hline')
        print(r' $x$ & ' + v3 + r' \\')
        print(r'\hline')
        print(r'\end{tabular}')
    else:
        print(r'\begin{tabular}{|c|c|}')
        print(r'\hline')
        print(v1 + ' & ' + v2 + r' \\')
        print(r'\hline')
        print(v3 + r' & $x$ \\')
        print(r'\hline')
        print(r'\end{tabular}')


def pourcenGen(n, N, p):
    # this function generate a question type "calculate x% of Q"
    # Q is random integer between the inputed bounds n (lower) & N (upper)
    # x is random integer between 1 and the inputed p
    Q = randint(n,N)
    x = randint(1, p)
    print(r'\item ' + str(x) + r' \% de ' + str(Q))

def evolGen(n, N, p):
    # this function generate a question type "calculate Q + x%"
    # Q is a random integer between the inputed bounds n (lower) & N (upper)
    # x is random integer between 1 and the inputed p
    # the direction of the evolution (increase/decrease) is chosen at random
    Q = randint(n,N)
    x = randint(1, p)
    if(randint(0,1)==0):
        print(r"\item Une augmentation de " + str(x) + r" \%"
        + r" d'une grandeur égale à " + str(Q) + '.')
    else:
        print(r"\item Une diminution de " + str(x) + r" \%"
        + r" d'une grandeur égale à " + str(Q) + '.')