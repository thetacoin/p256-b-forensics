# s40: (A) exponent-walk collision attack (split tax -> 0?); (B) protocol-given splits measured.
# Toy: p = 68719476997, b = 5, n = #E = 68719409263 (s38, Hasse-verified).
import time, random, math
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
negQ = (Q[0], (-Q[1]) % p); negP = (phiQ[0], (-phiQ[1]) % p)
print(f"toy ready: n = {n}; phi(Q) = lambda*Q confirmed (lambda = {lam})")

random.seed(1234)
d = random.randrange(1, n)

# ---------- (A) eigen-walk collision rho: R_i = a*Q + b*phi(Q) + c*R0, steps +-1, collision -> linear solve ----------
# NOTE (two bugs earned, kept):
#  (1) ADDITIVE-ONLY walks from [d]Q cannot see d: every reachable point is a coset
#      translate, so a collision's d cancels. d needs a MULTIPLICATIVE mixing step.
#  (2) Even the two-walk variant (A from [d]Q vs B from O; cross-collision does expose
#      d) trapped dynamically: the x*odd-mod-4 selector (MIX = 1 mod 4 => selector =
#      x mod 4) landed the degenerate seed Q[0] = 4 into a 2-cycle (measured: 3 stored
#      in 1.5M steps, 17.6 s). Debug artifact: s40_debug.py.
# Fix removing both hazards: single walk from the UNKNOWN seed R0 = [d]Q, bookkeeping
# R = [al]R0 + [be]Q; steps: x odd -> R = [c]R (al, be scale by c), x even -> R = R + Q.
# Self-collision: (al_i - al_j)*d = be_j - be_i -> d. The "split" is the per-step
# bookkeeping (exact integer updates); CVP calls = 0. Two c's measured: c = 2 (classic)
# and c = lambda (phi = coordinate scaling -- the endomorphism ITSELF is the mixing step).
C2 = 2
def rho_mult(c, cpoint=None, cap=2_000_000):
    seen = {}
    R = amul(d, Q); al = 1; be = 0
    seen[R] = (al, be)
    x = R[0]
    t0 = time.perf_counter()
    for step in range(1, cap + 1):
        if x & 1:
            if cpoint is None: R = aadd(R, R)          # [2]R
            else:              R = (cpoint*R[0] % p, R[1])   # phi(R) = [lambda]R, 1 mul
            al = al*c % n; be = be*c % n
        else:
            R = aadd(R, Q)
            be = (be + 1) % n
        prev = seen.get(R)
        if prev is not None:
            a2, b2 = prev
            den = (al - a2) % n
            if den:
                return (b2 - be) % n * invn(den) % n, step, len(seen), time.perf_counter() - t0
        else:
            seen[R] = (al, be)
        x = R[0]
    return None, cap, len(seen), time.perf_counter() - t0

for tag, c, cp in (("c = 2 (classic mixing)", C2, None), ("c = lambda (phi as mixing step)", lam, beta)):
    ds, steps_, mem, wall = rho_mult(c, cp)
    print(f"rho {tag}: d recovered = {ds == d} in {steps_} steps "
          f"({steps_/math.isqrt(n):.2f} x sqrt(n)), {mem} stored, {wall:.1f}s, "
          f"CVP calls = 0, group ops ~ {steps_}")

# ---------- (B) protocol splits: three policies over 2000 scalars ----------
# Jacobian machinery (s27 pattern)
def jdbl(P):
    if P is None: return None
    X, Y, Z = P
    XX = X*X % p; YY = Y*Y % p; YYYY = YY*YY % p
    S = 2*((X+YY)*(X+YY) - XX - YYYY) % p
    M = 3*XX % p
    X3 = (M*M - 2*S) % p; Y3 = (M*(S - X3) - 8*YYYY) % p
    return (X3, Y3, 2*Y*Z % p)
def jadd(P, Qq):
    if P is None: return Qq
    if Qq is None: return P
    X1, Y1, Z1 = P; X2, Y2, Z2 = Qq
    Z1Z2 = Z1*Z2 % p; U1 = X1*Z2*Z2 % p; U2 = X2*Z1*Z1 % p
    S1 = Y1*Z2*Z2*Z2 % p; S2 = Y2*Z1*Z1*Z1 % p
    R = (U2-U1) % p; T = (S2-S1) % p
    if R == 0: return jdbl(P) if T == 0 else None
    RR = R*R % p; R3 = RR*R % p; U1RR = U1*RR % p
    X3 = (T*T - R3 - 2*U1RR) % p; Y3 = (T*(U1RR - X3) - S1*R3) % p
    return (X3, Y3, Z1Z2*R % p)
QJ = (Q[0], Q[1], 1); PJ = (phiQ[0], phiQ[1], 1)
def pol_full(dv):
    R = None
    while dv:
        if dv & 1: R = jadd(R, QJ)
        QJx = jdbl(QJ); QJ = QJx; dv >>= 1
    return R
def pol_full2(dv):   # non-destructive copy
    P = QJ; R = None
    while dv:
        if dv & 1: R = jadd(R, P)
        P = jdbl(P); dv >>= 1
    return R
def round_div(a, bb): return (2*a + bb)//(2*bb)
def gauss(f1, f2):
    while True:
        n1 = f1[0]*f1[0] + f1[1]*f1[1]; n2 = f2[0]*f2[0] + f2[1]*f2[1]
        if n2 < n1: f1, f2 = f2, f1; n1, n2 = n2, n1
        if n2 == 0: break
        mu = round_div(2*(f1[0]*f2[0] + f1[1]*f2[1]), 2*n1)
        f2 = (f2[0] - mu*f1[0], f2[1] - mu*f1[1])
        if f2[0]*f2[0] + f2[1]*f2[1] >= n1: break
    return f1, f2
lb = lam if lam <= n//2 else lam - n
F1, F2 = gauss((n, 0), (-lb, 1))
def split(dv):
    t = (dv % n, 0); D = F1[0]*F2[1] - F1[1]*F2[0]
    c1 = round_div(2*(t[0]*F2[1] - t[1]*F2[0]), 2*D)
    c2 = round_div(2*(F1[0]*t[1] - F1[1]*t[0]), 2*D)
    best = None; bn = None
    for a in range(c1-2, c1+3):
        for b2 in range(c2-2, c2+3):
            L = (a*F1[0] + b2*F2[0], a*F1[1] + b2*F2[1])
            u = t[0] - L[0]; v = -L[1]
            if (u + lb*v) % n == dv % n:
                nm = u*u + v*v
                if bn is None or nm < bn: best, bn = (u, v), nm
    return best
def pol_inter(u, v):
    su = 1 if u >= 0 else -1; sv = 1 if v >= 0 else -1
    au, av = abs(u), abs(v)
    Qs = QJ if su > 0 else (QJ[0], -QJ[1] % p, 1)
    Ps = PJ if sv > 0 else (PJ[0], -PJ[1] % p, 1)
    L = max(au.bit_length(), av.bit_length())
    A = None
    for i in range(L-1, -1, -1):
        A = jdbl(A)
        if (au >> i) & 1: A = jadd(A, Qs)
        if (av >> i) & 1: A = jadd(A, Ps)
    return A

dlist = [random.randrange(1, n) for _ in range(20000)]
def aff(P):                       # Jacobian triples equal the point only up to Z-scaling
    X, Y, Z = P; zi = pow(Z, p-2, p)
    return (X*zi*zi % p, Y*zi*zi*zi % p)
# correctness spot check (bug earned: raw triple compare fails -- same point, different Z)
okF = all(aff(pol_full2(x)) == aff(pol_inter(*split(x))) for x in dlist[:20])
print(f"policy correctness (affine full == split-interleaved on 20): {okF}")

t0 = time.perf_counter()
for _ in range(1000): split(dlist[0])
t_cvp = (time.perf_counter() - t0)/1000
print(f"one CVP split: {t_cvp*1e6:.1f} us")

t0 = time.perf_counter()
for dv in dlist: pol_full2(dv)
t_full = time.perf_counter() - t0
t0 = time.perf_counter()
for dv in dlist:
    u, v = split(dv); pol_inter(u, v)
t_cvpol = time.perf_counter() - t0
t0 = time.perf_counter()
pairs = [split(dv) for dv in dlist]            # keygen phase (once per key)
t_keygen = time.perf_counter() - t0
print(f"keygen CVP phase (once per key, {len(dlist)} keys): {t_keygen*1e3:.0f} ms total")
t0 = time.perf_counter()
for (u, v) in pairs: pol_inter(u, v)
t_given = time.perf_counter() - t0
print(f"{len(dlist)} scalar mults: full {t_full:.1f}s | CVP-per-scalar {t_cvpol:.1f}s | protocol-given (keygen amortized) {t_given:.1f}s")
print(f"ratios: full/given = {t_full/t_given:.2f}; CVP-per-scalar/given = {t_cvpol/t_given:.2f}; CVP tax per mult = {(t_cvpol-t_given)*1e6/len(dlist):.1f} us")
print("=> (A) walk attacks: decompositions ARE the bookkeeping, CVP count = 0 (split tax structurally zero).")
print("   (B) protocol: given-split reaches the s27 corner; per-scalar CVP pays the measured tax; keygen-once amortizes it to ~0.")