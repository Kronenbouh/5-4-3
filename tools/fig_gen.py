from random import randint
import string

def pointsGen(N,p1,p2):
    # Generate N points
    # grid paramater p1 (horizontal) p2 (vecrtical)
    # May generate points in double
    p = list()
    for i in range(N):
        p.append((randint(0, p1),randint(0, p2)))
    return(p)


def figGen(N, p1, p2):
    # Generate a figure with the N points within a grid (0,0) to (p1,p2)
    # Generate the first N//2 points above the mid grid line (vertical wise)
    # Generate the last N-N//2 points below thd mid grid line
    # Progress from left to right, then right to left
    # Semi random selection
    # May bug if N is too-big regarding the area p1*p2
    print(r'\begin{center}')
    print(r'\begin{tikzpicture}')

    print(r'\draw[xstep=1cm, ystep=1cm, gray!30] (0,0) grid ('
    + str(p1+1) + r',' + str(p2+1) + r');')

    prev_abs = -1
    for i in range(N//2):
        prev_abs += randint(1,2)
        print(r'\coordinate (' + string.ascii_uppercase[i] + r') at ('
        + str(prev_abs) + r',' + str(randint(p2//2,p2)) + r');')
    max_abs = prev_abs
    for j in range(N-N//2):
        prev_abs -= randint(1,2)
        if(prev_abs<0):
            prev_abs = 0
        print(r'\coordinate (' + string.ascii_uppercase[N//2+j] + r') at ('
        + str(prev_abs) + r',' + str(randint(0,p2//2)) + r');')

    print(r'\coordinate (' + string.ascii_uppercase[N] + r') at ('
    + str(max_abs + randint(1,3)) + r',' + str(randint(1,p2//2)) + r');')
    print(r'\coordinate (' + string.ascii_uppercase[N+1] + r') at ('
    + str(max_abs + randint(3,max(8, p1))) + r',' + str(randint(p2//2,p2)) + r');')

    print(r'	\foreach \P [remember=\P as \lastP (initially A)] in {A,...,'
    + string.ascii_uppercase[N-1] + r',A}')
    print(r'{')
    print(r'\draw[black] (\lastP) -- (\P);')
    print(r'}')

