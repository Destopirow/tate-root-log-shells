"""Verify the numerical inputs of the round-six local Galois example.

Does not construct a Galois automorphism or verify which maps IUT permits.
"""
from fractions import Fraction
from math import gcd, isqrt, lcm

p, v, ell, r_power = 169889, 169891, 503, 21
assert all(n > 1 and all(n % m for m in range(2, isqrt(n) + 1))
           for n in (p, v, ell))

def order(a, m):
    assert gcd(a, m) == 1
    x, d = a % m, 1
    while x != 1:
        x = x * a % m
        d += 1
    return d

# Legendre j has p-adic pole order 42; Tate period has order 42.
# The unit part reduces to square mod p (its residue is a square times 1/256).
x = Fraction(p, v)**r_power
j = 256*(1-x+x*x)**3/(x*x*(1-x)**2)
assert j.denominator % p**(2*r_power) == 0
assert j.denominator % p**(2*r_power+1) != 0
unit_at_p = pow(v, 2*r_power, p)
unit_at_p = pow(256*unit_at_p, -1, p)
assert pow(unit_at_p, (p-1)//2, p) == 1

# Degree after the indicated tame radical and roots-of-unity adjunction.
assert order(p, ell) == 251 and order(p, 15) == 2 and order(p, 4) == 1
N = 15*ell
e = N // gcd(N, 2*r_power)
f = lcm(order(p, ell), order(p, 15), order(p, 4))
assert (e, f, e*f) == (2515, 502, 1262530)
assert e < p-1 and (p-1) % 3
assert gcd(r_power, ell) == 1
assert gcd(2*r_power, p) == 1

# A chosen r of order 21/503 has r^ell in the base. The j-th active
# multiplier r^(j*j), divided by p^ceil(b_j), has order in
# [-1+1/ell, -1/ell]. Its leading layer in I/pI is not the first.
labels = range(1, (ell+1)//2)
layers = []
for j in labels:
    b = Fraction(r_power*j*j, ell)
    ceil = -(-b.numerator // b.denominator)
    layer = e * (1 + b - ceil)
    assert layer.denominator == 1 and 5 <= layer <= 2510 and layer % 5 == 0
    layers.append(int(layer))
assert len(layers) == 251 and set(layers) <= set(range(5,e,5))
assert 1 + len(layers) < p  # union of at most 252 proper subspaces
assert 1+2+2*3 < f         # coarse root-field incidence bound
assert 252+2+2*3 < f       # including the shared fixed-label subspace

# Exact check behind the three-monomial independence argument: the
# Frobenius orbit of a primitive 503rd root has degree 251. Multiplying
# all exponents by a quadratic residue is a Frobenius action.
qr = {j*j % ell for j in range(1, ell)}
frob = {pow(p,j,ell) for j in range(251)}
assert qr == frob and (ell-1 not in qr) and 4 in qr
for k in range(2,ell):
    points = [0,1,k]
    if k in (251,252,253):
        points = sorted((4*i) % ell for i in points)
    max_gap = max(points[1]-points[0], points[2]-points[1], ell+points[0]-points[2])
    assert ell-max_gap <= 250
# Any triple is reachable from a reduced {0,1,k}: after shifting to
# zero, ±a^{-1} contains one quadratic residue, so send the second
# exponent to ±1 and shift again if its sign is negative.

# Optional four-monomial witness constructor, as used in the final proof.
# Its termination is guaranteed by 126 points in 5**3=125 boxes.
def four_term_certificate(indices):
    a, *rest = indices
    d = [(i-a) % ell for i in rest]
    boxes = {}
    for t in range(126):
        pt = tuple((t*i) % ell for i in d)
        key = tuple(j//101 for j in pt)
        if key in boxes:
            t0, old = boxes[key]
            m = t-t0
            sign = 1 if m in qr else -1
            assert (sign*m) % ell in frob
            ex = [0, *(sign*(j-k) for j,k in zip(pt,old))]
            ex = sorted(j-min(ex) for j in ex)
            assert len(set(ex)) == 4 and ex[-1] <= 200
            return ex
        boxes[key] = (t,pt)
    raise AssertionError("Pigeonhole principle violated")

from random import Random
rng = Random(503)
for _ in range(2000):
    four_term_certificate(rng.sample(range(ell), 4))

print("p, ell, e, f, labels:", p, ell, e, f, len(layers))
print("Normalized active layers are multiples of 5; min/max =", min(layers), max(layers))
print("q mod 503 has order 251; three-root exhaustive reduction and four-root witness checks: OK")
print("Numerical inputs only: no Galois lift or IUT membership is asserted.")
