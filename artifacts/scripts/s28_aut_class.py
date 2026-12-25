# s28: Aut order 6 orbit + class numbers of the Heegner discriminants by reduced-form enumeration
import math
from ecdsa.curves import SECP256k1
from sympy.ntheory.residue_ntheory import sqrt_mod
p2 = 2**256 - 2**32 - 977
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
rhs = (pow(N,3,p2)+7) % p2
y = pow(rhs,(p2+1)//4,p2)
s_p = sqrt_mod(-3 % p2, p2); inv2p = pow(2, p2-2, p2)
beta = ((s_p - 1) * inv2p) % p2
assert pow(beta,3,p2) == 1

# orbit of Q under (x,y) -> (beta*x, y) and (x,y) -> (x,-y): expect 6 distinct points
Q = (N, y)
orbit = set()
for k in range(3):
    xk = N * pow(beta, k, p2) % p2
    orbit.add((xk, y))
    orbit.add((xk, (-y) % p2))
print("orbit size under <phi, negation>:", len(orbit), "(expect 6)")
print("phi^3 = id on Q?", (N * pow(beta,3,p2) % p2, y) == Q)

# class numbers by reduced-form enumeration:
# (a,b,c), b^2-4ac = D, |b| <= a <= c; b >= 0 required when a == c or |b| == a.
def class_number(D):
    cnt = 0
    for a in range(1, math.isqrt(abs(D)//3) + 1):
        for b in range(-a, a+1):
            if (D - b*b) % (4*a) != 0: continue
            c = (b*b - D) // (4*a)
            if c < a: continue
            if a == c and b < 0: continue
            if a < c and abs(b) == a and b < 0: continue
            cnt += 1
    return cnt

for D in (-3,-4,-7,-8,-11,-19,-43,-67,-163):
    print(f"D = {D}: class number = {class_number(D)}")
print("d = -3 <-> secp256k1 (j = 0, computed s18); d = -4 <-> P-256 reduction mod 7 (j = 1728 mod 7, computed s17)")