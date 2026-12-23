"""Check the hidden-row separations and active-position bound."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

def fillers():
    for B in range(31,250,2):
        n = (B//4-1)//2*2+1
        for hidden in ({0},{1+4*i for i in range(n)}):
            filler = sorted(set(range(B))-hidden)
            h = len(filler)//2
            assert len(filler)==2*h
            def far(i,j):
                return min((i-j)%B,(j-i)%B)>3
            assert all(far(i,j) for i,j in combinations(hidden,2))
            assert all(far(i,j) for i,j in zip(filler[:h],filler[h:]))
    for u in range(7,51):
        # TV of the active-location reveal experiment.
        assert F(comb(6*u,u),comb(u*u,u))<=F(6,u)**u
    print("PASS Spaced rows, opposite pairs and active-set containment.")

if __name__=='__main__':
    fillers()
