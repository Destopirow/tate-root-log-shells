"""Round 7 finite checks. No assertions about interpretation of IUT morphisms."""
from math import gcd, isqrt, lcm
from fractions import Fraction
p, ell = 169889, 503
def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))
def order(a, n):
    assert gcd(a, n) == 1
    return next(i for i in range(1,n+1) if pow(a,i,n) == 1)
assert prime(p) and prime(ell)
e, f = 5*ell, lcm(order(p,4),order(p,15),order(p,ell))
D = e*f
assert (e,f,D) == (2515,502,1262530) and e+1 < p
assert order(p,ell) == 251
sq = {i*i % ell for i in range(1,ell)}
assert ell-1 not in sq and sq == {pow(p,i,ell) for i in range(251)}
# 26 multipliers into 25 boxes, span <= 200 after translation
assert 26 > 5**2 and 2*((ell-1)//5) == 200 < 251
layers = set()
for j in range(252):
    b = Fraction(21*j*j,ell)
    c = -(-b//1)
    k = e*(b-c+1)
    assert k.denominator == 1 and 1 < k <= e and k not in layers
    layers.add(k)
    assert k == (5*((21*j*j)%ell) if j else e)
    # raw Haar exponent per component and normalized exponent
    assert (e*b).denominator == 1
    assert (D**j*f*(e*b))/(D**(j+1)) == b
    assert j*(Fraction(1,e)-1) + (c-1+Fraction(1,e)) == c-(j+1)*(1-Fraction(1,e))
    if j:
        assert (e*b+1)+(e*b-1) == 2*(e*b)
blocks = [251,251,1]
assert sum(blocks) == ell
extra_dim = 3
cost = sum(min(2+extra_dim,t) for t in blocks)
assert cost == 11 and ell-(1+251)-extra_dim*cost == 218
assert 253 < p
print("ord503=251; e=2515; f=502; D=1262530")
print("252 distinct layers; 3 exceptional labels at most; >=218 usable exponents")
print("Packet and equal-average formulas OK; no morphism or source interpretation tested.")

