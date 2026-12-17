from random import choices, randint
from math import prod
import string

prime_list = [2,3,5,7,11]

def genNumber(n,force=0):
    # function to generate a number for prime decomposition specificaly
    # the number is created by randomly selecting n primes (event. repeated)
    # setting force to 1 force picking 11, the n-1 other primes are random
    if(force==0):
        tmp = choices(prime_list, weights=(3,3,2,2,1),k=n)
    else:
        tmp = choices(prime_list, weights=(3,3,2,2,1),k=n-1) + [11]
    return(prod(tmp))

def genPrimeDecomp():
    # function to generate a list of primes with exponent
    # primes selected beteween 2 & 13, exponents between 0 & 3
    # exponents selection is weighted
    # output for latex integration
    Nprime = len(prime_list)
    p = choices(range(4), weights=(3,4,4,1), k = Nprime+1)
    res = ""
    for i in range(Nprime):
        if(p[i]==0):
            continue
        elif(p[i]==1):
            res += str(prime_list[i]) + r" \times "
        else:
            res += str(prime_list[i]) + "^{" + str(p[i]) + r"} \times "
    if(p[Nprime]==1):
        res += "13"
    elif(p[Nprime]>1):
        res += "13^{" + str(p[Nprime]) + "}"
    return(res)

def genTwoNumb(seed,n):
    # function to generate two numbers with a same seed
    # seed is an arbitrary number
    # the seed is then multiplied by randomly selected primes
    # parameter n to select the number of primes to be mutiplied
    primes1 = choices(prime_list, weights=(3,3,2,2,1),k=n)
    primes2 = choices(prime_list, weights=(3,3,2,2,1),k=n)
    res1 = prod([seed]+primes1)
    res2 = prod([seed] + primes2)
    return(res1, res2)

def genExDivisors(seed, n):
    # generate two numbers using genTwoNumb(seed, n)
    # Type pgcd style exercice (latex)
    tmp = genTwoNumb(seed, n)
    print("\\begin{enumerate}")
    print("\\item Donner l'ensemble des diviseurs de " + str(tmp[0]) + " ;")
    print("\\item Donner l'ensemble des diviseurs de " + str(tmp[1]) + " ;")
    print("\\item Donner le plus grand diviseur commun de " + str(tmp[0]) +
    " et " + str(tmp[1]) + ".")
    print("\\end{enumerate}")


def genExPrime(N, n):
    # this function generate an exercise with N number to decompose in primes
    # the number of factors is set to n
    for i in range(N-1):
        print(string.ascii_uppercase[i] + " = " + str(genNumber(n,0)) + " \\qquad")
    print(string.ascii_uppercase[N-1] + " = " + str(genNumber(n,0)))

def genExIsDiv(N):
    # this function generates an exercises with N prime decompositions
    # decompositions generated with genPrimeDecomp
    for i in range(N):
        print(string.ascii_uppercase[i] + " = " + genPrimeDecomp() + r"\qquad")


