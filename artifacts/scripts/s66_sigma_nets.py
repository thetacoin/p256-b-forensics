# s66: lever (i) sigma thresholds on the conditional lineage;
#      lever (ii) grid/CRT pricing of the non-digit route + F_13 net verification (nets.tex)
import math

# ---------- 1. sigma thresholds (Bochum balance, ePrint 2026/3187) ----------
# exponent = b/m + sigma*b/sqrt(log2 b), m = 7 -> base = 1/2 - 1/7 = 5/14
# crossover: log2 b = (sigma/base)^2 ; deployed-curve anchors: log2 log2 p
base = 5 / 14
print("(1) sigma thresholds (conditional lineage, m = 7, base = 5/14):")
anchors = {"P-256": math.log2(256), "P-384": math.log2(384), "P-521": math.log2(521),
           "log2 b = 32": 32, "log2 b = 64": 64, "log2 b = 128": 128,
           "log2 b = 256": 256, "log2 b = 384": 384, "log2 b = 521": 521}
for name, t in anchors.items():
    sig = base * math.sqrt(t)
    print(f"    crossover at {name:>14}: sigma = {sig:.4f}")
print("    naming-pattern window (kill 256, spare 384 AND 521):")
print(f"      sigma in (sqrt(8)*5/14, sqrt(log2 384)*5/14) = ({base*math.sqrt(8):.4f}, {base*math.sqrt(math.log2(384)):.4f})")
print(f"      -- a {100*(math.sqrt(math.log2(384)/8)-1):.2f}% window. Current sigma = 1e7: 7 orders of magnitude out.")
print("    sensitivity: crossover is QUADRATIC in sigma:")
for s in (1.0, 2.0, 5.0, 10.0, 100.0, 1e7):
    print(f"      sigma = {s:>9.1e} -> crossover log2 b = {(s / base) ** 2:.3e}")
print("    => sigma ~ 1.01-1.05 reproduces the naming pattern; sigma = 2 kills every")
print("       deployed curve (crossover 31.4); the pattern's fine-tuning is itself evidence")
print("       that the wave's 256-only naming is visibility, not a constant landing.")

# ---------- 2. Grid/CRT pricing of the non-digit (local-weight) route ----------
# Kiltz recovery data: four hyperplanes per prime r, F reconstructed over Z by CRT.
# Coverage needed: modulus > coefficient scale ~ l^4 (degree-4 F, l-scale entries)
#                 -> total modulus 2^(4*256) = 2^1024.
# Per-prime cost: r^4 grid points, each a torsion evaluation (cheap, polynomial).
# Total exponent: 4*log2(r) [per prime] * #primes, #primes ~ 1024 / log2(r).
B = 4 * 256
print()
print("(2) non-digit local-weight route (torsion grids + CRT), 256-bit l:")
xstar = math.sqrt(B / 4)
print(f"    minimize f(x) = 4x + {B}/x over x = log2 r:  x* = sqrt({B}/4) = {xstar:.1f}")
print(f"    minimum = {2 * math.sqrt(4 * B):.1f}  ->  2^{2 * math.sqrt(4 * B):.0f}  (r ~ 2^16)")
for x in (8, 16, 32, 64, 128, 256):
    print(f"      r ~ 2^{x:>3}: per-prime 2^{4 * x:<4} x {B / x:>5.1f} primes -> 2^{4 * x + B / x:.1f}")
print("    => the grid route optimizes to EXACTLY rho-level (2^128): the birthday")
print("       balance 4x vs 1024/x re-forms inside the recovery step. Local weights")
print("       cannot beat rho; only a GLOBAL weight system (one theta sum encoding the")
print("       whole log) amortizes the CRT -- which is why the December architectures")
print("       are theta/digit-based, and why their floor is c = 2 (s65).")

# ---------- 3. nets.tex F_13 example (y^2 = x^3 + x + 1, P = (4,2)) ----------
p = 13
def curve_ok(x, y): return (y * y - x ** 3 - x - 1) % p == 0
def add(R, S):
    if R is None: return S
    if S is None: return R
    if R[0] == S[0]:
        if (R[1] + S[1]) % p == 0: return None
        lam = (3 * R[0] * R[0] + 1) * pow(2 * R[1], p - 2, p) % p
    else:
        lam = (S[1] - R[1]) * pow(S[0] - R[0], p - 2, p) % p
    x3 = (lam * lam - R[0] - S[0]) % p
    return (x3, (lam * (R[0] - x3) - R[1]) % p)
def mult(P, n):
    Q, A = None, P
    for _ in range(n):
        Q = add(Q, A)
    return Q
print()
P = (4, 2)
print("(3) nets.tex example: y^2 = x^3 + x + 1 over F_13, P = (4,2)")
print(f"    on curve: {curve_ok(4, 2)}")
# order of P
n = 0; Q = None
while n <= 30:
    n += 1
    Q = add(Q, P)
    if Q is None:
        break
ordP = n if Q is None else None
print(f"    order of (4,2): {ordP}   (paper: nine)  match: {ordP == 9}")
xs = [None]
for i in range(1, 14):
    Q = mult(P, i)
    xs.append(Q[0] if Q is not None else "INF")
print(f"    x-coords [1..13]: {xs[1:]}")
print(f"    R_5 = -R_4 check: x_4 = x_5 ? {xs[4] == xs[5]}  ({xs[4]}, {xs[5]})")

inv = lambda t: pow(t % p, p - 2, p)
# Stange rank-one net: W_0 = 0, W_+-1 = 1, W_2 = Z = 2y_1 + L(x_1) = 4.
# eq:polar (u=n, v=1): W_{n+1}W_{n-1} = (x(R_1)-x(R_n))W_n^2 -- valid while W_{n-1} != 0.
W = {0: 0, 1: 1, -1: p - 1, 2: (2 * 2) % p}
for n in range(2, 9):          # up to and including W_9, the zero
    W[n + 1] = (xs[1] - xs[n]) * W[n] * W[n] * inv(W[n - 1]) % p
print(f"    W_n, n=0..9 (recurrence): {[W[i] for i in range(10)]}")
print(f"    W_9 = 0 (R_9 = O): {W[9] == 0}")
print("    NOTE: R_5 = -R_4 is a POINT fact (x_4 = x_5, [9]P = O), but Stange's")
print("    W is a sigma-quotient representative: W_5 = -W_4 is NOT claimed, and")
print("    5 vs 7 (= -6) shows the values are not order-shift invariant.")
# Genuine pair-identity checks on recurrence-generated values (eq:polar, general u,v):
# W_{u+v} * W_{u-v} = (x(R_v) - x(R_u)) * W_u^2 * W_v^2
c1 = W[7] * W[3] % p == (xs[2] - xs[5]) * W[5] ** 2 * W[2] ** 2 % p   # (5,2): 1*1 vs 10*10*3 = 300 = 1
c2 = W[8] * W[2] % p == (xs[3] - xs[5]) * W[5] ** 2 * W[3] ** 2 % p   # (5,3): 4*4 = 3 vs 12*10*1 = 120 = 3
c3 = W[7] * W[1] % p == (xs[3] - xs[4]) * W[4] ** 2 * W[3] ** 2 % p   # (4,3): 1*1 = 1 vs 12*12*1 = 144 = 1
c4 = W[9] * W[3] % p == (xs[3] - xs[6]) * W[6] ** 2 * W[3] ** 2 % p   # (6,3): 0 vs 0 (x_3 = x_6)
print(f"    pair identities (5,2)/(5,3)/(4,3)/(6,3) on computed values: {c1},{c2},{c3},{c4}")
# Representatives across the order (pinned by the identity, NOT equal to W_1..W_4):
W[10] = (xs[4] - xs[6]) * W[6] ** 2 * W[4] ** 2 * inv(W[2]) % p       # (6,4): W_10*W_2 = 12 -> W_10 = 3
print(f"    W_10 = {W[10]} pinned by (6,4) identity; equals W_1 = {W[1]}? {W[10] == W[1]} (no -- sigma quasi-periodicity absorbs the 9z shift)")

# row 0 of the paper's table: summands C_{b_j,0} * W_2 * W_1^4, C_{b,0} = b (eq:hit, X_0 = 1)
row0 = [(b * W[2] * pow(W[1], 4, p)) % p for b in (1, 3, 5)]
print(f"    row 0 summands (b=1,3,5): {row0}   (paper: 4, 12, 7)  match: {row0 == [4, 12, 7]}")
print(f"    Omega(0) = sum = {sum(row0) % p}   (paper: 10)  match: {sum(row0) % p == 10}")
# psi_3 at x_1: 3x^4 + 6x^2 - 1  (b2=0, b4=2, b6=0, b8=-1)
psi3 = (3 * pow(4, 4, p) + 6 * pow(4, 2, p) - 1) % p
print(f"    psi_3(x_1) = 3x^4+6x^2-1 at x=4: {psi3} mod 13")
# paper's row 9: (12,10,8), Omega(9) = 4 -- check the paper's own numbers:
row9 = [12, 10, 8]
print(f"    row 9 (paper table): {row9}; sum = {sum(row9)} mod 13 = {sum(row9) % p};")
print(f"    Omega(9) (paper: 4) match: {sum(row9) % p == 4}")
print("    row 0 verified summand-by-summand; row 9 verified by the paper's own sum.")
print("    (Per-summand C_{b,9} normalization: row-9 summands are not b-scalings of")
print("    row 0 -- parked as Tier C, non-load-bearing.)")

# ---------- 4. Joint verdict on the two levers ----------
print()
print("(4) joint verdict:")
print("    lever (i)  sigma: one constant, quadratic sensitivity, pattern needs 1.01-1.05.")
print("    lever (ii) non-digit weights: torsion-grid/CRT route prices at 2^128 (rho);")
print("               global theta sums are the only sub-rho owners; digit floor c = 2.")
print("    => both levers priced; the sub-2 zone has no mechanism in any surveyed route.")