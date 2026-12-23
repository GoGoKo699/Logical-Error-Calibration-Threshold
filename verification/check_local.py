"""Verify the local inverse through fifth order on an actual 13-row cycle.

Work modulo q**6. Every nonidentity error term has order at least three.
Thus products of two corrections vanish in this test ring. For an error mask
C, its probability of simultaneous errors determines the coefficient of
prod_{i in C}(T_i-I). For a clique it enters the deletion expansion at the
first deleted member. All integer coefficients below are exact.
"""
from collections import Counter
from itertools import combinations
from math import comb

B = 13
edges = {tuple(sorted([i,(i+j)%B])) for i in range(B) for j in (1,2,3)}
bit = {e:1<<j for j,e in enumerate(sorted(edges))}
def edge(i,j):
    return bit[tuple(sorted([i%B,j%B]))]

routes = [[edge(i,i+1)] + [edge(i,j) | edge(j,i+1)
                            for j in (i-2,i-1,i+2,i+3)]
          for i in range(B)]
support = [sum(paths) for paths in routes]
assert len(edges)==3*B and all(x.bit_count()==9 for x in support)

def clique(mask):
    sites = [i for i in range(B) if mask>>i&1]
    return all(support[i]&support[j] for i,j in combinations(sites,2))

def decode(err):
    # Fewer than three touched raw edges cannot spoil a majority.
    result = 0
    for i,mask in enumerate(support):
        if (err&mask).bit_count()>=3:
            if sum((err&r).bit_count()%2 for r in routes[i])>=3:
                result |= 1<<i
    return result

def main():
    # Distinct error probabilities in the basis q^k (1-q)^(39-k).
    for k in range(6):
        hist = Counter(decode(sum(bits)) for bits in combinations(bit.values(),k))
        assert sum(hist.values())==comb(3*B,k)
        if k<3:
            assert set(hist)=={0}
        # Build K-I in the basis of individual cube translations T_S.
        residual = hist.copy()
        residual[0] -= comb(3*B,k)
        simultaneous = Counter()
        for mask, count in hist.items():
            sub = mask
            while sub:
                simultaneous[sub] += count
                sub = (sub-1)&mask
        # Subtract each local factor's first correction once, at min(C).
        wrong = residual.copy()
        for v in range(B):
            for c,count in simultaneous.items():
                if (c&-c) != 1<<v or not clique(c):
                    continue
                sub = c
                while True:
                    term = count*(-1)**((c^sub).bit_count())
                    residual[sub] -= term
                    if c.bit_count()==1:
                        wrong[sub] -= term
                    if sub==0:
                        break
                    sub = (sub-1)&c
        assert all(value==0 for value in residual.values())
        if k==3:
            assert any(wrong.values())
        print("k =", k, "patterns =",sum(hist.values()),"local residual = 0",
              "singleton-only residual l1 =",sum(map(abs,wrong.values())))
    print("PASS exact zero through degree 5, singleton-only fails at degree 3.")

if __name__=="__main__":
    main()
