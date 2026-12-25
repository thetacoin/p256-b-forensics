# s41: closing the eigen-orbit thread â€” public detection + linear solve for ALL orbit pairs.
# Toy from s38: p = 68719476997, b = 5, n = #E = 68719409263 (prime, Hasse-verified in s38).
from sympy import isprime, sqrt_mod
p, b, n = 68719476997, 5, 68719409263
assert isprime(p) and isprime(n) and p % 3 == 1 and n % 3 == 1

def inv(x): return pow(x, p-2, p)
def invn(x): return pow(x % n, n-2, n)
def aadd(P, Qq):
    if P is None: return Qq
    if Qq is None: return P
    if P[0] == Qq[0] and (P[1]+Qq[1]) % p == 0: return None
    if P == Qq: l = 3*P[0]*P[0] % p * inv(2*P[1]) % p
    else: l = (Qq[1]-P[1]) % p * inv((Qq[0]-P[0]) % p) % p
    x = (l*l - P[0] - Qq[0]) % p
    return (x, (l*(P[0]-x) - P[1]) % p)
def amul(k, P):
    R = None
    while k:
        if k & 1: R = aadd(R, P)
        P = aadd(P, P); k >>= 1
    return R
for x in range(2, 50):
    v = (x*x*x + b) % p
    if pow(v, (p-1)//2, p) == 1:
        Q = (x, sqrt_mod(v, p)); break
assert amul(n, Q) is None
sn = sqrt_mod(-3 % n, n); lam = ((sn-1)*pow(2, n-2, n)) % n
sp = sqrt_mod(-3 % p, p); beta = ((sp-1)*pow(2, p-2, p)) % p
phiQ = ((beta*Q[0]) % p, Q[1])
if amul(lam, Q) != phiQ and amul(lam*lam % n, Q) == phiQ: lam = lam*lam % n
print(f"toy ready; phi(Q) = lambda*Q; p < 2n => x mod n has <= 2 lifts: {p < 2*n}")

import random
random.seed(41)
d = random.randrange(1, n)
k1 = random.randrange(1, n)
hh = [1000 + 7*j for j in range(6)]                 # distinct hashes per position

# full orbit k_j = lambda^j * k1, signatures (r, s)
Rs = [amul(lam**j % n * k1 % n, Q) for j in range(6)]
rs = [R[0] % n for R in Rs]
ss = [(hh[j] + rs[j]*d) % n * invn(lam**j % n * k1 % n) % n for j in range(6)]

def detect(ra, rb, mult):
    # public check: r_b == beta^mult * r_a with the <= 2 lifts of x mod n
    bm = pow(beta, mult, p)
    return any((bm*(ra + t*n)) % p % n == rb for t in (0, 1))

# PART 1: detection stays public across ALL ordered pairs, using the orbit relation directly
det_ok = det_all = 0
pairs = []
for j in range(6):
    for k in range(6):
        if j == k: continue
        c = pow(lam, k - j, n)
        pairs.append((j, k, c))
        ok = detect(rs[j], rs[k], k - j)
        det_all += 1; det_ok += ok
print(f"PART 1: r-consistency detection across all {det_all} ordered pairs: {det_ok}/{det_all}")

# PART 2: linear solve from EVERY ordered pair (any known relation c: k_k = c*k_j)
sols = []; nondeg = 0
for j, k, c in pairs:
    num = (ss[j]*hh[k] - c*ss[k]*hh[j]) % n
    den = (c*ss[k]*rs[j] - ss[j]*rs[k]) % n
    if den == 0:
        print(f"  pair ({j},{k}): degenerate (den = 0)"); continue
    nondeg += 1
    sols.append(num * invn(den) % n == d)
print(f"PART 2: linear solve from all nondegenerate ordered pairs: {sum(sols)}/{nondeg} -> d exact")

# PART 3: the eigenvalue classes â€” ord(lambda) = 3, so 6 positions collapse to 3 classes;
# within a class the multiplier is 1 (degenerate pair), across classes c in {lam, lam^2}.
cls = [pow(lam, j, n) for j in range(6)]
from sympy import factorint
ordl = n - 1
for q in factorint(n - 1):
    while ordl % q == 0 and pow(lam, ordl // q, n) == 1:
        ordl //= q
print(f"PART 3: ord(lambda) = {ordl} (divisor-based, not scan); "
      f"lambda classes over the orbit: {sorted(set(cls))} ({len(set(cls))} distinct)")
cross = [(j, k) for j in range(6) for k in range(6) if j != k and cls[j] != cls[k]]
print(f"cross-class ordered pairs (all solvable): {len(cross)}")
cnt = 0
for j, k in cross:
    c = pow(lam, k - j, n)
    num = (ss[j]*hh[k] - c*ss[k]*hh[j]) % n
    den = (c*ss[k]*rs[j] - ss[j]*rs[k]) % n
    cnt += num * invn(den) % n == d
print(f"cross-class solve: {cnt}/{len(cross)} -> d exact")
print("=> orbit thread CLOSED: detection public at every position (s39 pairs + all ordered pairs here),")
print("   linear solve exact at every nondegenerate pair; eigen-orbit nonces = O(1) ECDLP break, self-revealing via r-values.")
