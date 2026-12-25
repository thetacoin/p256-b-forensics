# s38: attack-side ratio at cleaner halving — BSGS on j=0 curve, n ~ 2^36, via CM trace formula.
# 4p = L^2 + 3M^2, L = 1 mod 3 => #E(y^2=x^3+b) = p+1-a, a = alpha*L + beta*M indexed by b's class mod 6.
import math, time, random
from sympy import isprime, nextprime, sqrt_mod

def find_LM(p):
    # convention verified on p=7: p = L^2 + 3M^2, L = 1 mod 3, M > 0; traces = {+-L+-3M, +-2L}
    lim = math.isqrt(p)
    for L in range(1 - 3*lim, lim + 1, 3):
        d = p - L*L
        if d < 0 or d % 3: continue
        M = math.isqrt(d//3)
        if M*M*3 == d and M > 0: return L, M
    return None

def omega(p):
    # canonical cube root of unity: the one <= (p-1)/2 (deterministic across primes)
    s = sqrt_mod(-3 % p, p)
    w = (s - 1)*pow(2, p-2, p) % p
    w2 = (-1 - w) % p
    return min(w, w2)

def class_of(b, p):
    w = omega(p)
    c2 = pow(b, (p-1)//2, p); c3v = pow(b, (p-1)//3, p)
    c3 = 0 if c3v == 1 else (1 if c3v == w else 2)
    c2r = 0 if c2 == 1 else 1
    for c in range(6):
        if c % 2 == c2r and c % 3 == c3: return c
    raise ValueError

CAND = [(-2,0),(2,0),(1,3),(1,-3),(-1,3),(-1,-3)]   # coefficient vectors over (L, M)

def calibrate(p0):
    L, M = find_LM(p0)
    sq = bytearray(p0)
    for y in range(1, p0): sq[y*y % p0] = 1
    m = {}
    for b in range(1, p0):          # skip b = 0 mod p0 (cusp degeneration)
        cnt = 0
        for x in range(p0):
            v = (x*x*x + b) % p0
            if v == 0: cnt += 1
            elif sq[v]: cnt += 2
        a = p0 + 1 - (cnt + 1)
        c = class_of(b, p0)
        hits = [i for i,(al,be) in enumerate(CAND) if al*L + be*M == a]
        assert hits, f"p={p0} b={b} a={a} not in candidate set"
        if c in m: assert m[c] == hits[0], f"map inconsistent p={p0}"
        m[c] = hits[0]
    assert len(m) == 6 and len(set(m.values())) == 6
    return m

MAPS = {}
for p0 in (7, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97):
    MAPS[p0] = calibrate(p0)
uniq = set(tuple(sorted(m.items())) for m in MAPS.values())
print(f"cross-prime consistency of the trace map: {len(uniq) == 1} ({len(MAPS)} primes)")
MAP = MAPS[97]
print(f"trace map: {MAP}")

# regression: s37's toy must be reproduced by the formula
pT, bT = 2097211, 7
LT, MT = find_LM(pT)
cT = class_of(bT, pT)
aT = sum(k*x for k, x in zip(CAND[MAP[cT]], (LT, MT)))
print(f"regression p=2097211 b=7: (L,M) = ({LT},{MT}), class = {cT}, a = {aT}, #E formula = {pT+1-aT}, s37 measured = 2098699, match = {pT+1-aT == 2098699}")
if pT + 1 - aT != 2098699:
    # diagnostics: all representations and which candidate matches the measured trace
    a_meas = pT + 1 - 2098699
    reps = []
    lim = math.isqrt(pT)
    for Lc in range(-lim, lim + 1):
        d = pT - Lc*Lc
        if d >= 0 and d % 3 == 0:
            Mc = math.isqrt(d//3)
            if Mc*Mc*3 == d: reps.append((Lc, Mc))
    print(f"measured a = {a_meas}; representations: {reps}")
    for (Lc, Mc) in reps:
        hit = [i for i, (al, be) in enumerate(CAND) if al*Lc + be*Mc == a_meas]
        print(f"  rep ({Lc},{Mc}): candidates matching measured trace: {hit}")

# search p ~ 2^36 for #E prime and = 1 mod 3
t_start = time.perf_counter()
p = nextprime(1 << 36)
found = None
while p < (1 << 38) and time.perf_counter() - t_start < 200:
    if p % 3 == 1:
        LM = find_LM(p)
        if LM:
            L, M = LM
            for b in (7, 1, 2, 3, 5, 6):
                a = sum(k*x for k, x in zip(CAND[MAP[class_of(b, p)]], (L, M)))
                E = p + 1 - a
                if isprime(E) and E % 3 == 1:
                    found = (p, b, E); break
    if found: break
    p = nextprime(p + 6)
p, b, n = found
print(f"toy: p = {p}, b = {b}, #E = n = {n} (prime, n mod 3 = {n%3}), n.bit_length = {n.bit_length()}")

# point of order n, lambda, beta, phi check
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
for x in range(2, 100):
    v = (x*x*x + b) % p
    if pow(v, (p-1)//2, p) == 1:
        Q = (x, pow(v, (p+1)//4, p) if p % 4 == 3 else sqrt_mod(v, p)); break
print(f"Q of order n: {amul(n, Q) is None}")
sn = sqrt_mod(-3 % n, n); lam = ((sn-1)*pow(2, n-2, n)) % n
sp = sqrt_mod(-3 % p, p); beta = ((sp-1)*pow(2, p-2, p)) % p
phiQ = ((beta*Q[0]) % p, Q[1])
lam2 = lam*lam % n
if amul(lam, Q) == phiQ:
    print("phi(Q) = lambda*Q: True (direct pairing)")
elif amul(lam2, Q) == phiQ:
    lam = lam2
    print("phi(Q) = lambda*Q: True (after pairing lam -> lam^2; root-convention fix)")
else:
    print("phi(Q) = lambda*Q: FALSE both pairings -- stop")
    raise SystemExit(1)
print(f"#E = n rigorously: n | #E (Q has order n) and Hasse gives #E/n <= (p+1+2*sqrt(p))/n = {(p+1+2*math.isqrt(p))/n:.4f} < 2 => #E = n")

# Jacobian arithmetic (s27 pattern, a = 0)
def jdbl(P):
    if P is None: return None
    X,Y,Z = P
    XX = X*X % p; YY = Y*Y % p; YYYY = YY*YY % p
    S = 2*((X+YY)*(X+YY) - XX - YYYY) % p
    M = 3*XX % p
    X3 = (M*M - 2*S) % p; Y3 = (M*(S - X3) - 8*YYYY) % p; Z3 = 2*Y*Z % p
    return (X3, Y3, Z3)
def jadd(P, Qq):
    if P is None: return Qq
    if Qq is None: return P
    X1,Y1,Z1 = P; X2,Y2,Z2 = Qq
    Z1Z2 = Z1*Z2 % p; U1 = X1*Z2*Z2 % p; U2 = X2*Z1*Z1 % p
    S1 = Y1*Z2*Z2*Z2 % p; S2 = Y2*Z1*Z1*Z1 % p
    R = (U2-U1) % p; T = (S2-S1) % p
    if R == 0: return jdbl(P) if T == 0 else None
    RR = R*R % p; R3 = RR*R % p; U1RR = U1*RR % p
    X3 = (T*T - R3 - 2*U1RR) % p; Y3 = (T*(U1RR - X3) - S1*R3) % p
    return (X3, Y3, Z1Z2*R % p)
def aff(P):
    if P is None: return None
    X,Y,Z = P; zi = pow(Z, p-2, p)
    return (X*zi*zi % p, Y*zi*zi*zi % p)
OPS = {"dbl":0,"add":0}
def jdbl_c(P): OPS["dbl"] += 1; return jdbl(P)
def jadd_c(P, Qq): OPS["add"] += 1; return jadd(P, Qq)
def mul_j(k, PJ):
    R = None
    while k:
        if k & 1: R = jadd_c(R, PJ)
        PJ = jdbl_c(PJ); k >>= 1
    return R
QJ = (Q[0], Q[1], 1); PQJ = (phiQ[0], phiQ[1], 1)
R = mul_j(random.Random(9).randrange(1, n), QJ)
d = None
# recover d via affine reference (one 36-bit mul, fine)
random.seed(9); d = random.Random(9).randrange(1, n)
Raff = amul(d, Q)
print(f"target d prepared: {d.bit_length()}-bit scalar")

# ---- O(1) split: Gauss-reduced lattice CVP on Lambda = {(u,v): u + lam*v = 0 mod n} ----
def round_div(a, b): return (2*a + b)//(2*b)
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
print(f"reduced basis norms: {math.isqrt(F1[0]**2+F1[1]**2)}, {math.isqrt(F2[0]**2+F2[1]**2)} (sqrt(n) = {math.isqrt(n)})")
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
probes = [7, 123456, n-1, d]
print(f"split exactness: {all((split(x)[0] + lb*split(x)[1]) % n == x % n for x in probes)}")

def split_mul(u, v):
    su = 1 if u >= 0 else -1; sv = 1 if v >= 0 else -1
    au, av = abs(u), abs(v)
    Qs = QJ if su > 0 else (QJ[0], (-QJ[1]) % p, 1)
    Ps = PQJ if sv > 0 else (PQJ[0], (-PQJ[1]) % p, 1)
    L = max(au.bit_length(), av.bit_length())
    A = None
    for i in range(L-1, -1, -1):
        A = jdbl_c(A)
        if (au >> i) & 1: A = jadd_c(A, Qs)
        if (av >> i) & 1: A = jadd_c(A, Ps)
    return A

m = math.isqrt(n) + 1
print(f"BSGS m = {m}")
# baby table (additive; Jacobian accumulation, affine storage)
OPS["dbl"] = OPS["add"] = 0
t0 = time.perf_counter()
baby = {None: 0}
acc = None
for j in range(1, m):
    acc = jadd_c(acc, QJ)
    baby[aff(acc)] = j
t_baby = time.perf_counter() - t0
baby_ops = OPS["add"]
print(f"baby phase: {t_baby:.1f}s, {baby_ops} additions")

# vanilla giant phase: [(-i*m) mod n]*Q, then + R, lookup
OPS["dbl"] = OPS["add"] = 0
t0 = time.perf_counter(); found1 = None
for i in range(1, m):
    S = aff(jadd_c(R, mul_j((n - (i*m) % n) % n, QJ)))   # [d-im]Q = [j]Q
    if S in baby: found1 = i*m + baby[S]; break
t_v = time.perf_counter() - t0
v_ops = OPS["dbl"] + OPS["add"]
print(f"vanilla: recovered {found1 == d}; {t_v:.1f}s; ops dbl+add = {v_ops}")

# GLV giant phase: split, interleaved
OPS["dbl"] = OPS["add"] = 0
t0 = time.perf_counter(); found2 = None
for i in range(1, m):
    dv = (n - (i*m) % n) % n
    u, v = split(dv)
    S = aff(jadd_c(R, split_mul(u, v)))
    if S in baby: found2 = i*m + baby[S]; break
t_g = time.perf_counter() - t0
g_ops = OPS["dbl"] + OPS["add"]
print(f"GLV:     recovered {found2 == d}; {t_g:.1f}s; ops dbl+add = {g_ops}")
print(f"wall speedup: {t_v/t_g:.2f};  op-count speedup: {v_ops/g_ops:.2f}")
print(f"scalar widths: full {n.bit_length()} bits -> halves ~{math.isqrt(n).bit_length()} bits (clean halving)")