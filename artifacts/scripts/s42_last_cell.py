# s42: LAST CELL (hybrid detect-or-walk) + MOONSHOT CHECK: the collapse is scalar-only.
# Part 1: 36-bit toy -- detection+solve timed vs c=2 rho fallback; mod-3 facts for p2/n2/N.
import time, random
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

def sign(k, h):
    R = amul(k, Q)
    r = R[0] % n
    return r, (h + r*d) % n * invn(k) % n
def detect(ra, rb):
    return any((beta*(ra + t*n)) % p % n == rb for t in (0, 1))

random.seed(42)
d = random.randrange(1, n)
k1 = random.randrange(1, n); k2 = lam*k1 % n

# --- hybrid step 1: on-orbit detection + O(1) solve, timed ---
t0 = time.perf_counter()
r1, s1 = sign(k1, 1000)
r2, s2 = sign(k2, 2000)
ok_det = detect(r1, r2)
d_sol = (s1*2000 - lam*s2*1000) % n * invn((lam*s2*r1 - s1*r2) % n) % n
t_hyb = time.perf_counter() - t0
print(f"on-orbit pair: detection {ok_det}; solve == d: {d_sol == d}; wall {t_hyb*1e6:.0f} us (2 signs + detect + solve)")

# --- control: independent nonce -> detection fails, hybrid must fall back ---
k3 = random.randrange(1, n)
r3, s3 = sign(k3, 2000)
print(f"control independent nonce: detection {detect(r1, r3)} (expect False)")

# --- fallback: c = 2 mixing rho (s40 pattern) on the same d ---
def rho(cap=2_000_000):
    seen = {}
    R = amul(d, Q); al = 1; be = 0
    seen[R] = (al, be)
    x = R[0]
    t0 = time.perf_counter()
    for step in range(1, cap + 1):
        if x & 1:
            R = aadd(R, R); al = al*2 % n; be = be*2 % n
        else:
            R = aadd(R, Q); be = (be + 1) % n
        prev = seen.get(R)
        if prev is not None:
            a2, b2 = prev
            den = (al - a2) % n
            if den:
                return (b2 - be) % n * invn(den) % n, step, time.perf_counter() - t0
        else:
            seen[R] = (al, be)
        x = R[0]
    return None, cap, time.perf_counter() - t0
ds, steps_, t_rho = rho()
print(f"fallback rho (c = 2): d {ds == d}; {steps_} steps; {t_rho:.1f}s")
print(f"hybrid ratio fallback/hybrid = {t_rho/t_hyb:,.0f}x -- detection short-circuits the search")
print(f"MOD-3 FACTS: n(toy) = {n % 3}; secp256k1 n mod 3 =", end=" ")
n2 = 115792089237316195423570985008687907852837564279074904382605163141518161494337
p2 = 2**256 - 2**32 - 977
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
print(f"{n2 % 3}; p2 mod 3 = {p2 % 3}; N mod 3 = {N % 3}; N mod 49 = {N % 49}; N mod 7 = {N % 7}")

# ---- Part 2: 256-bit scale -- secp256k1 full collapse + P-256 scalar-only route ----
pR = int("ffffffff00000001000000000000000000000000ffffffffffffffffffffffff", 16)
nR = int("ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551", 16)
n2 = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
assert n2 == 115792089237316195423570985008687907852837564279074904382605163141518161494337
GK = (int("79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798", 16),
      int("483ada7726a3c4655da4fbfc0e1108a8fd17b448a68554199c47d08ffb10d4b8", 16))
GR = (int("6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296", 16),
      int("4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5", 16))
assert (GK[1]**2 - GK[0]**3 - 7) % p2 == 0
assert (GR[1]**2 - GR[0]**3 + 3*GR[0] - N) % pR == 0      # P-256: a = -3, b = N
print(f"curve checks: secp256k1 G on y^2 = x^3 + 7 True; P-256 G on y^2 = x^3 + N True (b = N, the verdict object)")
print(f"mod 3: n2 = {n2 % 3}; p2 = {p2 % 3}; nR = {nR % 3}; pR = {pR % 3}")

def cube_root_mod(m):
    for g in (2, 3, 5, 6, 7, 10):
        x = pow(g, (m-1)//3, m)
        if x != 1:
            assert pow(x, 3, m) == 1
            return x
    raise ValueError

def curve(p_, n_, a_):
    def invn_(x): return pow(x % n_, n_-2, n_)
    def add_(P, Qq):
        if P is None: return Qq
        if Qq is None: return P
        if P[0] == Qq[0] and (P[1]+Qq[1]) % p_ == 0: return None
        if P == Qq: l = (3*P[0]*P[0] + a_) % p_ * pow(2*P[1], p_-2, p_) % p_
        else: l = (Qq[1]-P[1]) % p_ * pow((Qq[0]-P[0]) % p_, p_-2, p_) % p_
        x = (l*l - P[0] - Qq[0]) % p_
        return (x, (l*(P[0]-x) - P[1]) % p_)
    def mul_(k, P):
        R = None
        while k:
            if k & 1: R = add_(R, P)
            P = add_(P, P); k >>= 1
        return R
    return invn_, mul_

# --- secp256k1: full collapse at 256 bits (geometry present: detection via beta in F_p) ---
invn2, mul2 = curve(p2, n2, 0)
lam2 = cube_root_mod(n2); beta2 = cube_root_mod(p2)
# resolve the (lambda, beta) ROOT PAIRING (s38 gotcha, now at 256 bits):
# the pair must satisfy [lam]G = (beta*Gx, Gy); try all four sign choices.
paired = None
for lb in (lam2, lam2*lam2 % n2):
    for bb in (beta2, beta2*beta2 % p2):
        if mul2(lb, GK) == (bb*GK[0] % p2, GK[1]):
            paired = (lb, bb); break
    if paired: break
assert paired, "root pairing not resolvable"
lam2, beta2 = paired
print(f"secp256k1 root pairing resolved: lambda = {lam2}, beta = {beta2} (defining check True)")
random.seed(4242)
d2 = random.randrange(1, n2)
k1 = random.randrange(1, n2); k2 = lam2*k1 % n2
R1 = mul2(k1, GK); R2 = mul2(k2, GK)
r1 = R1[0] % n2; r2 = R2[0] % n2
s1 = (1111 + r1*d2) % n2 * invn2(k1) % n2
s2 = (2222 + r2*d2) % n2 * invn2(k2) % n2
det2 = any((beta2*(r1 + t*n2)) % p2 % n2 == r2 for t in (0, 1))   # p2 < 2*n2 => <= 2 lifts
dsol2 = (s1*2222 - lam2*s2*1111) % n2 * invn2((lam2*s2*r1 - s1*r2) % n2) % n2
print(f"secp256k1 256-bit: detection {det2}; linear solve == d: {dsol2 == d2}")

# --- P-256 (b = N): scalar-only route (solve + public verification; no geometry needed) ---
if nR % 3 == 1:
    invnR, mulR = curve(pR, nR, -3)
    lamR = cube_root_mod(nR)
    random.seed(4243)
    d3 = random.randrange(1, nR)
    k1b = random.randrange(1, nR); k2b = lamR*k1b % nR
    T1 = mulR(k1b, GR); T2 = mulR(k2b, GR)
    rb1 = T1[0] % nR; rb2 = T2[0] % nR
    sb1 = (3333 + rb1*d3) % nR * invnR(k1b) % nR
    sb2 = (4444 + rb2*d3) % nR * invnR(k2b) % nR
    dsol3 = (sb1*4444 - lamR*sb2*3333) % nR * invnR((lamR*sb2*rb1 - sb1*rb2) % nR) % nR
    print(f"P-256 256-bit (b = N): nR = 1 mod 3, lambda order 3; linear solve == d: {dsol3 == d3}")
    k1c = (3333 + rb1*dsol3) % nR * invnR(sb1) % nR     # recover k1 from signature 1
    print(f"P-256 public verification: k2 == lambda*k1 from candidate d: {k2b == lamR*k1c % nR}")
else:
    print(f"P-256: nR = {nR % 3} mod 3 -- no order-3 scalar eigenvalue; collapse unavailable on P-256")
print(f"N as a scalar modulus: N mod 3 = {N % 3} (order-3 part absent even scalarly); N mod 49 = {N % 49}")