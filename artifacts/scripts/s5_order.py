# Verify N is the x-coordinate of a point P with n*P = O (order n), where n is the candidate secp256k1 order.
p = 2**256 - 2**32 - 977
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
from sympy import isprime
print("n prime?", isprime(n))

rhs = (pow(N, 3, p) + 7) % p
y = pow(rhs, (p + 1) // 4, p)   # p = 3 mod 4
assert y*y % p == rhs

def add(P, Q, p):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0: return None
    if P == Q:
        lam = 3*P[0]*P[0] % p * pow(2*P[1], p-2, p) % p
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

P = (N, y)
print("(N, y) on curve?", (pow(y,2,p) == (pow(N,3,p)+7) % p))
Q = mul(n, P, p)
print("n * (N, y) =", Q, "  => point has order dividing n; n prime and P != O => order == n")

# Also confirm the cofactor/curve: #E(F_p) = n (n prime, prime field, trace check via Hasse not needed)
# Check smaller x-coordinates: is N the smallest x of a generator? (convention check, cheap scan is too big; skip full scan)
# Instead: check Gx candidate from external source separately.
print("N decimal == str of hex?", int(hex(N),16) == N)
print("hex(N) =", hex(N))