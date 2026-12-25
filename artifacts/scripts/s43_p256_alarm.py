# s43: coordinate-level alarm on P-256 (no endomorphism): does it exist, and what does it cost?
# ALARM A (coordinate): from r1, enumerate lifts/sings, run [lambda]P by full scalar mult, compare x mod n.
# ALARM B (algebraic): solve candidate d from two signatures, verify k2 = lambda*k1 (O(1) field ops).
import time, random
pR = int("ffffffff00000001000000000000000000000000ffffffffffffffffffffffff", 16)
nR = int("ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551", 16)
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
GR = (int("6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296", 16),
      int("4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5", 16))
assert (GR[1]**2 - GR[0]**3 + 3*GR[0] - N) % pR == 0     # G on y^2 = x^3 - 3x + N, b = N
assert pR % 4 == 3                                       # sqrt via (p+1)/4 exponent
OPS = {"add": 0}
def inv(x): return pow(x, pR-2, pR)
def invn(x): return pow(x % nR, nR-2, nR)
def add(P, Qq):
    OPS["add"] += 1
    if P is None: return Qq
    if Qq is None: return P
    if P[0] == Qq[0] and (P[1]+Qq[1]) % pR == 0: return None
    if P == Qq: l = (3*P[0]*P[0] - 3) % pR * inv(2*P[1]) % pR
    else: l = (Qq[1]-P[1]) % pR * inv((Qq[0]-P[0]) % pR) % pR
    x = (l*l - P[0] - Qq[0]) % pR
    return (x, (l*(P[0]-x) - P[1]) % pR)
def mul(k, P):
    R = None
    while k:
        if k & 1: R = add(R, P)
        P = add(P, P); k >>= 1
    return R
for g in (2, 3, 5, 6, 7, 10):
    lamR = pow(g, (nR-1)//3, nR)
    if lamR != 1: break
assert lamR != 1 and pow(lamR, 3, nR) == 1
print(f"P-256 ready: b = N; lambda order 3; pR mod 4 = {pR % 4}")

random.seed(43)
d = random.randrange(1, nR)
k1 = random.randrange(1, nR)
k2 = lamR*k1 % nR
h1, h2 = 5555, 6666
R1 = mul(k1, GR); R2 = mul(k2, GR)
r1 = R1[0] % nR; r2 = R2[0] % nR
s1 = (h1 + r1*d) % nR * invn(k1) % nR
s2 = (h2 + r2*d) % nR * invn(k2) % nR
print(f"pointwise sanity: R2 == [lambda]R1 (fresh mul): {R2 == mul(lamR, R1)}")

# ---- ALARM A: coordinate-level, candidate enumeration ----
def coord_alarm(ra, rb):
    OPS["add"] = 0
    t0 = time.perf_counter()
    hits = 0
    for t in (0, 1):                        # x mod n has <= 2 lifts (pR < 2*nR)
        x = ra + t*nR
        if x >= pR: continue
        v = (x**3 - 3*x + N) % pR
        if pow(v, (pR-1)//2, pR) != 1: continue
        y = pow(v, (pR+1)//4, pR)
        for ys in (y, (-y) % pR):
            P = mul(lamR, (x, ys))
            if P is not None and P[0] % nR == rb: hits += 1
    return hits, OPS["add"], time.perf_counter() - t0

hitsA, opsA, wallA = coord_alarm(r1, r2)
print(f"ALARM A on-orbit: hits = {hitsA}; group ops = {opsA}; wall {wallA*1e3:.1f} ms")

# control: off-orbit independent nonce
k1c = random.randrange(1, nR)
R1c = mul(k1c, GR)
r1c = R1c[0] % nR
s1c = (h1 + r1c*d) % nR * invn(k1c) % nR
hitsC, opsC, wallC = coord_alarm(r1c, r2)
print(f"ALARM A control (off-orbit): hits = {hitsC} (expect 0); group ops = {opsC}")

# ---- ALARM B: algebraic, O(1) field ops ----
t0 = time.perf_counter()
dsol = (s1*h2 - lamR*s2*h1) % nR * invn((lamR*s2*r1 - s1*r2) % nR) % nR
k1c2 = (h1 + r1*dsol) % nR * invn(s1) % nR
okB = (dsol == d) and (k2 == lamR*k1c2 % nR)
wallB = time.perf_counter() - t0
print(f"ALARM B on-orbit: d == {dsol == d}; k2 == lambda*k1 verification: {k2 == lamR*k1c2 % nR}; wall {wallB*1e6:.0f} us (2 inversions + ~10 field mults)")
dsolC = (s1c*h2 - lamR*s2*h1) % nR * invn((lamR*s2*r1c - s1c*r2) % nR) % nR
k1c3 = (h1 + r1c*dsolC) % nR * invn(s1c) % nR
print(f"ALARM B control (off-orbit): d == {dsolC == d} (expect False); verification: {k2 == lamR*k1c3 % nR} (expect False)")

# ---- scale comparison vs BSGS ----
m = int(nR**0.5)
bsgs_ops = m * 256 * 2                       # ~sqrt(n) giant-step scalar mults, ~256 dbl + adds each (order of magnitude)
print(f"BSGS-scale group ops ~ {bsgs_ops:.2e} (~2^{m.bit_length()-1} giant mults); ALARM A ops = {opsA} -> ratio ~ 2^{(bsgs_ops/opsA).log2() if False else ''}")
import math
print(f"ratio BSGS/ALARM-A ~ {bsgs_ops/opsA:.2e} ~ 2^{math.log2(bsgs_ops/opsA):.0f}")
print(f"ALARM B vs ALARM A wall: {wallA/wallB:,.0f}x -- the algebraic alarm is the cheap one even on a non-CM curve")