# s18: QR mod SECP256k1 p, two-curve coincidence, backdoor-shaped structures
import math
from sympy import isprime, factorint
from ecdsa.curves import SECP256k1, NIST256p
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291

p2 = 2**256 - 2**32 - 977
print("p2 prime?", isprime(p2))
n2 = int(SECP256k1.order)
print("SECP256k1 order n2 (library) =", n2)
print("n2 prime?", isprime(n2))
c2 = SECP256k1.curve
print("SECP256k1 curve: a =", int(c2.a()), "b =", int(c2.b()))

# QR structure of N over F_{p2}
rhs = (pow(N,3,p2) + 7) % p2
leg = pow(rhs, (p2-1)//2, p2)
print("(N^3+7) mod p2 Legendre =", leg, "=> QR" if leg == 1 else "=> non-QR")
y2 = pow(rhs, (p2+1)//4, p2) if p2 % 4 == 3 else None
print("p2 mod 4 =", p2 % 4)
if y2 is not None and (y2*y2) % p2 == rhs:
    print("Q = (N, y2) on E'(F_p2)? True; y2 =", y2)
    # order of Q: divides #E(F_p2); n2 prime (h=1 per Bitcoin Wiki) => full order unless Q = O
    def inv(x): return pow(x, p2-2, p2)
    def add(P,Qq):
        if P is None: return Qq
        if Qq is None: return P
        if P[0]==Qq[0] and (P[1]+Qq[1])%p2==0: return None
        if P==Qq: lam = (3*P[0]*P[0])%p2*inv(2*P[1])%p2
        else: lam = (Qq[1]-P[1])%p2*inv((Qq[0]-P[0])%p2)%p2
        x=(lam*lam-P[0]-Qq[0])%p2
        return (x,(lam*(P[0]-x)-P[1])%p2)
    def mul(k,P):
        R=None
        while k:
            if k&1: R=add(R,P)
            P=add(P,P); k>>=1
        return R
    print("n2 * Q =", mul(n2,(N,y2)))
    print("=> N is an abscissa of a FULL-ORDER point on SECP256k1 too (a priori prob ~ 1/2 for a random element to be a QR abscissa)")

# traces / anomalies / supersingularity for both curves
c1 = NIST256p.curve
p1 = int(c1.p()); n1 = int(NIST256p.order)
t1 = p1 + 1 - n1; t2 = p2 + 1 - n2
print("P-256 trace t1 =", t1, "| anomalous?", n1 == p1, "| supersingular?", t1 % p1 == 0)
print("SECP256k1 trace t2 =", t2, "| anomalous?", n2 == p2, "| supersingular?", t2 % p2 == 0)
print("p2 mod 3 =", p2 % 3, "-> cube roots of unity in F_p2; j(E')=0 (a=0,b=7): CM by Z[sqrt(-3)], automorphism group order 6")

# j-invariant of P-256 mod p1 (compute, not recall)
a1 = int(c1.a()); b1 = int(c1.b())
disc = (4*pow(a1,3,p1) + 27*pow(b1,2,p1)) % p1
j1 = (1728 * 4 * pow(a1,3,p1) * pow(disc, p1-2, p1)) % p1
print("j(P-256) mod p1 =", j1)
print("j == 0 or 1728 mod p1?", j1 == 0, j1 == 1728 % p1)

# special-form / SNFS-relevant factorizations of the two field primes +- 1
print("p2 - 1 =", p2 - 1)
print("factorint(p2-1, limit=10**6) =", factorint(p2-1, limit=10**6))
print("factorint(p2+1, limit=10**6) =", factorint(p2+1, limit=10**6))
print("p1 - 1 hex-words sparse?", hex(p1-1))
print("factorint(p1-1, limit=10**6) =", factorint(p1-1, limit=10**6))
print("factorint(p1+1, limit=10**6) =", factorint(p1+1, limit=10**6))
print("p2 = 2^256 - 2^32 - 977: three-term polynomial in 2 -> SNFS-friendly special form (structural fact)")
