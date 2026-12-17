from random import randint, choices
from math import ceil

def genSerie(n,L,U):
    # function to generate a serie of n integers
    # L for bound, U for upper bound
    res = ""
    for i in range(n-1):
        res += str(randint(L,U)) + " ; "
    res += str(randint(L,U))
    return(res)

def genBooks(L, U, T):
    # generate a random number of books across 3 categories
    # Total number of books is controled by T
    # Hence, the number of books in the fourth category is controled by T - random
    # L and U for the lower and upper bounds for a number in a category
    # T must be large enough or may be negative
    res = [randint(L,U)*10 for i in range(3)]
    categories = [' policiers', ' de littérature anglaise', ' de science-fiction',
    ' de littérature française']
    for i in range(3):
        print(r'\item ' + str(res[i]) + ' livres' + categories[i] + r' ;')
    print(r'\item ' + str(T*10-sum(res)) + ' livres' + categories[3] + r'.')

def distri(L,U,coeff):
    # generate a probability distribution kinda discrete normal
    # coeff is the progression ration
    res = list()
    if((U-L)%2==0):
        for i in range((U-L)//2):
            if(i==0):
                res.append(1)
            else:
                res.append(res[i-1]*coeff)
        for i in range((U-L)//2,U-L):
            res.append(res[U-L-i-1])
    else:
        for i in range((U-L)//2+1):
            if(i==0):
                res.append(1)
            else:
                res.append(res[i-1]*coeff)
        for i in range((U-L)//2,U-L):
            res.append(res[U-L-i-1])
    return(res)

def genNotes(N, moy,coeff):
    # generate N-1 random integer (supposed to be grades) around the moy
    # the moy is the known average of the N grades
    # the Nth grade is left to be guessed
    # coeff is the progression ration
    U = 20-moy
    L = -moy
    tmp = [i for i in range(L,U)]
    w = distri(L,U,coeff)
    var = choices(tmp, weights=w,k=(N-1))
    val = list()
    res = ""
    for v in var:
        val.append(moy+v)
        res += str(moy+v) + r', '
    val.append(moy*N-sum(val))
    res += str(val[N-1])
    return(res)

def genRepar(N):
    # generate a repartition of N individual in 4 categories
    res = list()
    pourc = list()
    toPrint1 = ''
    toPrint2 = ''
    langue = ['Allemand', 'Espagnol', 'Italien', 'Anglais']
    for i in range(3):
        pourc.append(randint(1,4)*10)
        res.append(int(N*pourc[i]/100))
        toPrint1 += str(pourc[i]) + r'/' + langue[i] + r', '
        toPrint2 += str(res[i]) + ' & '
    pourc.append(100-sum(pourc))
    res.append(N-sum(res))
    toPrint1 += str(pourc[3]) + r'/' + langue[3]
    toPrint2 += str(res[3]) + r' \\'
    print(toPrint1)
    print(toPrint2)

def genConfit():
    # generate kg of confitures sales, very specific for one exo
    # variable T for total weight
    flav = ['Fraise','Framboise','Pêche','Abricot','Mirabelle','Cassis','Figue']
    poids = list()
    for i in range(len(flav)-1):
        tmp = randint(0,4)+1/4*randint(0,3)
        if(tmp==0):
            poids.append(0.25)
        else:
            poids.append(tmp)
        print(str(flav[i]) + r' & ' + str(poids[i]) + r' \\')
    poids.append(ceil(sum(poids))-sum(poids))
    print(str(flav[len(flav)-1]) + r' & ' + str(poids[len(flav)-1]) + r' \\')
    print(sum(poids))