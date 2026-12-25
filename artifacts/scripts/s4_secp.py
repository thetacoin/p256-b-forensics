# Structural check: is N a secp256k1 object?
p = 2**256 - 2**32 - 977          # candidate secp256k1 field prime (UNVERIFIED constant — verify below)
n_order = None
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291

# verify p is prime
from sympy import isprime
print("p = 2^256 - 2^32 - 977 is prime?", isprime(p))
print("N < p?", N < p, " N mod p =", N % p)
print("p decimal =", p)

# secp256k1: y^2 = x^3 + 7 mod p. If N is an x-coordinate, N^3+7 must be a QR.
rhs = (pow(N, 3, p) + 7) % p
qr = pow(rhs, (p - 1) // 2, p)
print("(N^3+7) mod p =", rhs)
print("Legendre (N^3+7 / p) =", qr, "=> QR" if qr == 1 else "=> non-QR or 0")
if qr == 1:
    # recover y and check order-related sanity
    y = pow(rhs, (p + 1) // 4, p)  # p ≡ 3 mod 4
    print("p mod 4 =", p % 4)
    print("y^2 == rhs?", (y*y) % p == rhs)
    print("y =", y)
    print("y decimal =", y)

# group order of secp256k1 (UNVERIFIED constant: n = order). Compute via ... can't easily; instead check candidate:
# known n (UNVERIFIED): 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
print("candidate order n =", n)
print("N vs n: N/n =", N / n, " N == n?", N == n, " N > n?", N > n)
print("n decimal =", n)
print("digit subsequence check: str(n) contains str(N)?", str(n).find(str(N)))
print("str(N) in str(n)?", str(n).find(str(N)) , str(N).find(str(n)) if len(str(n))<=len(str(N)) else -1)
print("hex(n) =", hex(n))
print("N vs 2^256, 3^k, k!: ", N < 2**256, 2**256 < N)