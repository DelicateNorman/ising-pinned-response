"""Exact independent spin and two-copy computations. Standard Python, assertions on."""
from itertools import product
from fractions import Fraction as Q
from functools import lru_cache
from math import prod

# r=exp(2K) on an edge; (a,b) on a vertex means exp(2g)=a/b.
# Multiply each edge weight by exp(K) and use vertex weights (a,b).
def direct(edges, fields):
    n = len(fields)
    pairs = [(i,j) for i in range(n) for j in range(i,n)]
    z = 0
    m = [0]*n
    raw = dict.fromkeys(pairs, 0)
    for s in product([1,-1], repeat=n):
        w = prod(r for i,j,r in edges if s[i] == s[j])
        w *= prod(ab[t<0] for ab,t in zip(fields,s))
        z += w
        for i in range(n):
            m[i] += w*s[i]
        for i,j in pairs:
            raw[i,j] += w*s[i]*s[j]
    cov = {ij:Q(z*t-m[ij[0]]*m[ij[1]],z*z) for ij,t in raw.items()}
    return z,cov,{ij:Q(t,z) for ij,t in raw.items()}


def replica(edges, cap):
    n = len(cap)
    all_sites = (1 << n)-1
    pairs = [(i,j) for i in range(n) for j in range(i,n)]
    def members(mask):
        return [i for i in range(n) if (mask >> i) & 1]
    @lru_cache(None)
    def induced(mask, local):
        sites = members(mask)
        z = 0
        corr = {(i,j):0 for i in sites for j in sites if i<=j}
        for plus in range(1 << n):
            if plus & ~mask:
                continue
            w = prod(r*r for i,j,r in edges if i in sites and j in sites
                     and ((plus>>i) ^ (plus>>j)) & 1 == 0)
            for i,ab in zip(sites,local):
                w *= ab[1-((plus>>i)&1)]**2
            z += w
            for i,j in corr:
                corr[i,j] += w * (1 - 2*(((plus>>i) ^ (plus>>j)) & 1))
        return z,corr
    def evaluate(field):
        weights = {}
        nums = dict.fromkeys(pairs, 0)
        for d in range(1 << n):
            u = all_sites ^ d
            dz, rec = induced(d, ())
            uz, _ = induced(u, tuple(field[i] for i in members(u)))
            pref = prod(a*b for a,b in (field[i] for i in members(d)))
            pref *= prod(r for i,j,r in edges if ((d>>i) ^ (d>>j)) & 1)
            weights[d] = pref*dz*uz
            for ij,t in rec.items():
                nums[ij] += 2*t*pref*uz
        zz = sum(weights.values())
        return weights,zz,{ij:Q(t,zz) for ij,t in nums.items()}
    return evaluate

def verify(edges, limits):
    n = len(limits)
    cap = tuple((k,1) for k in limits)
    compute = replica(edges, cap)
    high,_,_ = compute(cap)
    _,lo,raw0 = direct(edges, cap)
    _,hi,_ = direct(edges, [(1,1)]*n)
    for d,w in high.items():
        bits = [1<<i for i in range(n) if not (d>>i)&1]
        for x in bits:
            for y in bits:
                if x < y:
                    assert w*high[d+x+y] >= high[d+x]*high[d+y]
    tested = strict = reversed_raw = checked = 0
    for g in product(*[[(k,1),(1,k),(1,1)] for k in limits]):
        weights, zz, cov = compute(g)
        z, target, raw = direct(edges,g)
        assert z*z == zz and cov == target
        for d,w in weights.items():
            for i in range(n):
                if not (d>>i)&1:
                    t = d+(1<<i)
                    assert high[t]*w <= high[d]*weights[t]
                    checked += 1
        for ij,value in cov.items():
            assert lo[ij] <= value <= hi[ij]
            assert abs(raw[ij]) <= raw0[ij]
            strict += lo[ij] < value < hi[ij]
            reversed_raw += raw[ij] < raw0[ij] and lo[ij] < value
            tested += 1
    assert strict and reversed_raw
    print(n,'sites: covariance tests',tested,'strict both sides',strict,
          'raw vs centered reversals',reversed_raw,'ratio checks',checked)


verify([(0,1,2),(1,2,4),(0,2,3)], [3,4,5])
verify([(0,1,2),(1,2,2),(0,3,3),(1,4,5),(2,5,3),(3,4,2),(4,5,4)],
       [4,3,2,2,5,3])
