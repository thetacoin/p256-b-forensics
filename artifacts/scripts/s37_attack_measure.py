# s37: attack-side measurement — BSGS on a toy j=0 curve, vanilla vs lambda-split giant steps
# plus: mod-7 degeneracy of BOTH curves (N's splitting place)
import math, time, random
from sympy import isprime, nextprime, factorint, sqrt_mod
from ecdsa.curves import SECP256k1, NIST256p

# ---------- find a toy: p = 1 mod 3 (CM present), #E with large prime order n = 1 mod 3 ----------
def find_toy(p_lo=1 << 21, p_hi=1 << 24, b=7):
    # single b (7, secp256k1's), scan primes p = 1 mod 3 upward from 2^21; O(p) per candidate
    p = nextprime(p_lo)
    while p < p_hi:
        if p % 3 == 1:
            sq = bytearray(p)
            for y in range(1, p):
                sq[y*y % p] = 1
            cnt = 0
            for x in range(p):
                v = (x*x*x + b) % p
                if v == 0: cnt += 1
                elif sq[v]: cnt += 2
            E = cnt + 1
            fac = factorint(E)
            n = max(fac)
            if isprime(n) and n >= (1 << 19) and n % 3 == 1:
                return p, b, E, n
        p = nextprime(p + 6)
    return None

p, b, E, n = find_toy()
assert p is not None, "no toy found in range"
print(f"toy curve: p = {p} (p mod 3 = {p%3}), b = {b}, #E = {E}, large prime order n = {n} (n mod 3 = {n%3})")

# point of exact order n
def inv(x): return pow(x, p-2, p)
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
h = E // n
Q = None
for x in range(2, 200):
    v = (x*x*x + b) % p
    if not pow(v, (p-1)//2, p) == 1: continue
    y = pow(v, (p+1)//4, p) if p % 4 == 3 else None
    if y is None:
        # Tonelli for p = 3 mod 4 fallback
        from sympy.ntheory.residue_ntheory import sqrt_mod
        y = sqrt_mod(v, p)
    P = amul(h, (x, y))
    if P is not None:
        Q = P; break
print(f"base Q of exact order n: {amul(n, Q) is None}")

# lambda, beta
s_n = sqrt_mod(-3 % n, n); inv2n = pow(2, n-2, n)
lam = ((s_n - 1) * inv2n) % n
s_p = sqrt_mod(-3 % p, p); inv2p = pow(2, p-2, p)
beta = ((s_p - 1) * inv2p) % p
assert pow(lam, 3, n) == 1 and pow(beta, 3, p) == 1
phiQ = ((beta*Q[0]) % p, Q[1])
print(f"phi(Q) = lambda*Q on toy? {amul(lam, Q) == phiQ}")

# ---------- BSGS: d = i*m + j; baby table j*Q (additions); giant steps [-i*m]*R ----------
random.seed(5)
d = random.randrange(1, n)
R = amul(d, Q)
m = math.isqrt(n) + 1
ops = {"dbl": 0, "add": 0}
def counted_mul(k, P):
    R = None
    while k:
        if k & 1: R = aadd(R, P); ops["add"] += 1
        P = aadd(P, P); ops["dbl"] += 1; k >>= 1
    return R

t0 = time.perf_counter()
baby = {}
Pt = None
for j in range(m):
    baby[Pt] = j
    Pt = aadd(Pt, Q)
t_baby = time.perf_counter() - t0

t0 = time.perf_counter()
found = None
for i in range(1, m):
    S = aadd(R, counted_mul((n - (i*m) % n) % n, Q))   # j*Q = R + (-i*m)*Q
    if S in baby:
        found = i*m + baby[S]; break
t_giant = time.perf_counter() - t0
print(f"vanilla BSGS: d recovered = {found == d} (d = {found}); baby {t_baby:.2f}s, giant {t_giant:.2f}s, m = {m}")

# ---------- GLV BSGS: same baby table; giant steps via exact (u, v) split, interleaved ----------
# O(1) split: lattice Lambda = {(u,v) : u + lam*v = 0 mod n}, basis (n,0), (-lam,1);
# Gauss-reduce, then CVP of target (d,0) by rounding in the reduced basis (+-2 window), exact verify.
def round_div(a, b):  # nearest integer of a/b, exact for ints
    return (2*a + b) // (2*b)

def gauss_reduce(f1, f2):
    while True:
        n1 = f1[0]*f1[0] + f1[1]*f1[1]
        n2 = f2[0]*f2[0] + f2[1]*f2[1]
        if n2 < n1: f1, f2 = f2, f1; n1, n2 = n2, n1
        if n2 == 0: break
        mu = round_div(2*(f1[0]*f2[0] + f1[1]*f2[1]), 2*n1)
        f2 = (f2[0] - mu*f1[0], f2[1] - mu*f1[1])
        if f2[0]*f2[0] + f2[1]*f2[1] >= n1: break
    return f1, f2

lb = lam if lam <= n//2 else lam - n          # balanced lambda
F1, F2 = gauss_reduce((n, 0), (-lb, 1))
print(f"reduced lattice basis: {F1}, {F2}  (norms ~ sqrt(n) = {math.isqrt(n)})")

def split(dv):
    t = (dv % n, 0)
    D = F1[0]*F2[1] - F1[1]*F2[0]
    c1 = round_div(2*(t[0]*F2[1] - t[1]*F2[0]), 2*D)
    c2 = round_div(2*(F1[0]*t[1] - F1[1]*t[0]), 2*D)
    best = None; bestnorm = None
    for a in range(c1-2, c1+3):
        for b in range(c2-2, c2+3):
            L = (a*F1[0] + b*F2[0], a*F1[1] + b*F2[1])
            u = t[0] - L[0]; v = -L[1]
            if (u + lb*v) % n == dv % n:
                nm = u*u + v*v
                if bestnorm is None or nm < bestnorm:
                    best, bestnorm = (u, v), nm
    return best
ops2 = {"dbl": 0, "add": 0}
def counted_split2(u, v):
    su = 1 if u >= 0 else -1; sv = 1 if v >= 0 else -1
    au, av = abs(u), abs(v)
    L = max(au.bit_length(), av.bit_length())
    Qs = Q if su > 0 else (Q[0], (-Q[1]) % p)
    Ps = phiQ if sv > 0 else (phiQ[0], (-phiQ[1]) % p)
    A = None
    for i in range(L-1, -1, -1):
        A = aadd(A, A); ops2["dbl"] += 1
        if (au >> i) & 1: A = aadd(A, Qs); ops2["add"] += 1
        if (av >> i) & 1: A = aadd(A, Ps); ops2["add"] += 1
    return A
# correctness of split on probes
probes = [7, 12345, n-1, d] + [(n - (i*m) % n) % n for i in (1, 2, m//2, m-1)]
exact = all((split(x)[0] + lam*split(x)[1]) % n == x % n for x in probes)
print(f"split exactness (u + lam*v == d) on {len(probes)} probes: {exact}")

t0 = time.perf_counter()
found2 = None
for i in range(1, m):
    dv = (n - (i*m) % n) % n
    u, v = split(dv)
    S = aadd(R, counted_split2(u, v))   # [u]Q + [v]phi(Q) = [u + lam*v]Q = [dv]Q
    if S in baby:
        found2 = i*m + baby[S]; break
t_glv = time.perf_counter() - t0
print(f"GLV BSGS: d recovered = {found2 == d}; giant phase {t_glv:.2f}s vs vanilla {t_giant:.2f}s")
print(f"giant-phase speedup (wall): {t_giant/t_glv:.2f};  ops: vanilla dbl+add {ops['dbl']+ops['add']}, GLV {ops2['dbl']+ops2['add']}")
print(f"per-op scaling check: full scalar ~{n.bit_length()} bits vs split halves ~{math.isqrt(n).bit_length()} bits")

# ---------- mod-7 degeneracy of BOTH curves ----------
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
print("\nmod-7 place (N's splitting place):")
print(f"  P-256 b mod 7 = {N % 7} -> curve y^2 = x^3 + {N%7} mod 7: discriminant -432b^2 mod 7 = {(-432*(N%7)**2) % 7} -> {'SINGULAR (cusp)' if (-432*(N%7)**2) % 7 == 0 else 'smooth'}")
print(f"  secp256k1 b = 7 mod 7 = {7 % 7} -> y^2 = x^3 mod 7: discriminant 0 -> SINGULAR (cusp)")
print(f"  cusp smooth part = F_7^*, order {7-1} — same count as the Aut label set (numerology flag: Tier D)")
print("  both curves degenerate to the SAME cusp mod 7 — the place where d = -3 splits (s29) is degenerate for both b's.")