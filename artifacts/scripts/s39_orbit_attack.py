# s39: the eigen-orbit attack — when nonces satisfy k2 = lambda*k1, the ECDLP becomes LINEAR.
# Toy from s38: p = 68719476997 (37 bits), b = 5, n = #E = 68719409263 prime, n = 1 mod 3.
import random
from sympy import isprime, sqrt_mod
p, b, n = 68719476997, 5, 68719409263
assert isprime(p) and isprime(n) and p % 3 == 1 and n % 3 == 1 and p < 2*n   # p < 2n => x mod n has <= 2 lifts

def inv(x): return pow(x, p-2, p)          # field inverse mod p (x-coordinates)
def invn(x): return pow(x % n, n-2, n)     # scalar inverse mod n (k, s, r, d, h)
def aadd(P, Q):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0] and (P[1]+Q[1]) % p == 0: return None
    if P == Q: l = 3*P[0]*P[0] % p * inv(2*P[1]) % p
    else: l = (Q[1]-P[1]) % p * inv((Q[0]-P[0]) % p) % p
    x = (l*l - P[0] - Q[0]) % p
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
R1x = amul(lam, Q)                       # = phi(Q)-style check target
phiQ = ((beta*Q[0]) % p, Q[1])
if amul(lam, Q) == phiQ: pass
elif amul(lam*lam % n, Q) == phiQ: lam = lam*lam % n
else: raise SystemExit("pairing failed")
print(f"toy rebuilt: p = {p}, n = {n}; phi(Q) = lambda*Q with lambda = {lam} (pairing fixed)")

random.seed(77)
d = random.randrange(1, n)
h1, h2 = 12345, 54321
k1 = random.randrange(1, n)
k2 = lam * k1 % n

def sign(k, h):
    R = amul(k, Q)
    r = R[0] % n
    s = (h + r*d) % n * invn(k) % n
    return R, r, s
R1, r1, s1 = sign(k1, h1)
R2, r2, s2 = sign(k2, h2)
print(f"point-level check: k2*Q == phi(k1*Q)? {R2 == ((beta*R1[0]) % p, R1[1])}")

# PUBLIC detection from r-values alone (x mod n has <= 2 lifts since p < 2n):
def detect(r_a, r_b):
    return any((beta*(r_a + t*n)) % p % n == r_b for t in (0, 1))
print(f"detection r2 = beta*r1 (public, t in {{0,1}}): {detect(r1, r2)}")

# LINEAR solve: k2 = lam*k1  =>  s2*lam*(h1 + r1*d) = s1*(h2 + r2*d)
num = (s1*h2 - lam*s2*h1) % n
den = (lam*s2*r1 - s1*r2) % n
dsol = num * invn(den) % n
print(f"linear solve recovers d exactly? {dsol == d}")

# CONTROL 1: independent nonce (no linear relation at all) -> detection fails, claimed-eigen solve gives wrong d
k2c = random.randrange(1, n)
R2c, r2c, s2c = sign(k2c, h2)
dd_c = (s1*h2 - lam*s2c*h1) % n * invn((lam*s2c*r1 - s1*r2c) % n) % n
print(f"control (independent nonce): detection {detect(r1, r2c)} (expect False); claimed-eigen solve == d? {dd_c == d} (expect False)")
# CONTROL 2: KNOWN non-eigen relation c = lam+1 -> still linear (any known c works): honest positive control
c = (lam + 1) % n
k2b = c * k1 % n
R2b, r2b, s2b = sign(k2b, h2)
dd_b = (s1*h2 - c*s2b*h1) % n * invn((c*s2b*r1 - s1*r2b) % n) % n
print(f"control (known c = lam+1): solve == d? {dd_b == d} (True expected: ANY known linear relation makes it linear)")

# FULL ORBIT: k_j = lam^j * k1, j = 0..5 — the Aut-6 orbit of nonces; pairs (0,j) with lj != 1 solve d
print("\norbit k_j = lambda^j * k1 (j = 0..5), per-position hashes h1 + j:")
hh = [h1 + j for j in range(6)]
Rs = [amul(lam**j % n * k1 % n, Q) for j in range(6)]
rs = [R[0] % n for R in Rs]
ss = [(hh[j] + rs[j]*d) % n * invn(lam**j % n * k1 % n) % n for j in range(6)]
sols = []
for j in range(6):
    lj = lam**j % n
    # orbit consistency of r-values (public check, lifts t in {0,1}):
    ok_r = any((pow(beta, j, p)*(rs[0] + t*n)) % p % n == rs[j] for t in (0, 1))
    if lj == 1:
        print(f"  j={j}: k_j = k_1 (degenerate pair, same signature) — r-consistency {ok_r}")
        continue
    # s_j * lj * (h_0 + r_0 d) = h_j + r_j d  =>  linear in d:
    num = (ss[0]*hh[j] - lj*ss[j]*hh[0]) % n
    den = (lj*ss[j]*rs[0] - ss[0]*rs[j]) % n
    dd = num * invn(den) % n
    sols.append(dd == d)
    # residuals of the two signature equations (should be 0 if the system is consistent)
    res0 = (ss[0]*k1 - hh[0] - rs[0]*d) % n
    resj = (ss[j]*(lj*k1 % n) - hh[j] - rs[j]*d) % n
    print(f"  j={j}: r-consistency {ok_r}; solve {dd == d} (res0={res0}, resj={resj}, den={den})")
print(f"all nondegenerate orbit positions solve d linearly: {all(sols)} ({len(sols)} pairs)")
print("=> when the nonce sequence lives on the eigen-orbit, ECDLP = O(1) linear algebra; the Aut-6 structure is the attack surface.")