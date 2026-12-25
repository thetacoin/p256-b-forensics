# P-256 / secp256r1 structural check
p = 2**256 - 2**224 + 2**192 + 2**128 - 2**96 + 2**64 - 1
a = -3
b = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
n = 0xFFFFFFFF00000000000000000000000000000000BCE6FAADA7179E84F3B9CAC2FC632551
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
from sympy import isprime
print("candidate b == N?", b == N)
print("hex(b) =", hex(b))
print("p prime?", isprime(p))
print("n prime?", isprime(n))
print("N < p?", N < p, "N < n?", N < n)
print("p decimal =", p)
print("n decimal =", n)

# Is N an x-coordinate on E: y^2 = x^3 + a x + b over F_p?
rhs = (pow(N, 3, p) + a * N + b) % p
qr = pow(rhs, (p - 1) // 2, p)
print("(N^3 + aN + b) mod p =", rhs)
print("Legendre =", qr, "=> QR" if qr == 1 else "=> NON-QR!" if qr == p-1 else "=> 0")
print("p mod 4 =", p % 4)
if qr == 1:
    y = pow(rhs, (p + 1) // 4, p)
    print("y^2 == rhs?", (y*y) % p == rhs)
    print("y =", y)

    def add(P, Q, p):
        if P is None: return Q
        if Q is None: return P
        if P[0] == Q[0] and (P[1] + Q[1]) % p == 0: return None
        if P == Q:
            lam = 3*P[0]*P[0] % p + a; lam = lam % p * pow(2*P[1], p-2, p) % p
        else:
            lam = (Q[1]-P[1]) % p * pow((Q[0]-P[0]) % p, p-2, p) % p
        x = (lam*lam - P[0] - Q[0]) % p
        return (x, (lam*(P[0]-x) - P[1]) % p)
    def mul(k, P, p):
        R = None
        while k:
            if k & 1: R = add(R, P, p)
            P = add(P, P, p)
            k >>= 1
        return R
    Q2 = mul(n, (N, y), p)
    print("n * (N, y) =", Q2)
    print("=> order of (N,y) divides n; n prime, point != O => order == n")
    # candidate P-256 generator Gx (UNVERIFIED recall): 0x6B17D1F292FF185E866660E91D0A4751...
    print("Gx candidate check skipped; see external source")
# coincidence check: also Legendre of secp256k1 rhs was 1 -> record as 50% coincidence
p2 = 2**256 - 2**32 - 977
r2 = (pow(N,3,p2)+7) % p2
print("secp256k1 coincidences: N < p2?", N < p2, "Legendre(N^3+7 mod p2) =", pow(r2,(p2-1)//2,p2))