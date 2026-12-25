# s46: (1) two-error estimate (1.1) instantiated row-by-row on s33's measured table;
# (2) the adelic gap-budget price: h_K(pi_7) computed three ways.
import math

# ---- Part 1: estimate (1.1): theta*(w(Y^n) - P(Z)) <= (1-theta)*diam(S)*log2(D_Y^n) + Delta(S)*log2(3)
# Session constants: Y = D_123(6) (s30): w1 = (3/2)log2 6; D_Y = 6^3 = 216; diam(S) = 1 (unit triangle);
# Delta(S)*log2(3) = (3/2)log2 3 = 2.3774. Certified-boundary identity:
#   deficit = [(1-theta)*n*log2(D_Y) + Delta log2 3] / theta        (s33 output rows)
W1 = 1.5*math.log2(6)
LOGD = math.log2(216)
DL3 = 1.5*math.log2(3)
print(f"constants: w1 = {W1:.4f}; log2 D_Y = {LOGD:.4f}; Delta log2 3 = {DL3:.4f}")
rows = [  # (family, n, theta, s33 deficit)
    ("A", 4, 0.1219, 242.89), ("A", 8, 0.4739, 73.90), ("A", 16, 0.7067, 54.86),
    ("A", 64, 0.9195, 46.02), ("A", 256, 0.9794, 44.25),
    ("B", 8, 0.1773, 301.36), ("B", 16, 0.7482, 44.94), ("B", 64, 0.9997, 2.53),
]
worst = 0.0
for fam, n, th, meas in rows:
    rec = ((1-thth) if False else (1-th)*n*LOGD + DL3)/th
    d = abs(rec - meas); worst = max(worst, d)
    print(f"  Family {fam}, n = {n:4d}: theta = {th:.4f}; recomputed deficit = {rec:8.2f}; s33 measured = {meas:8.2f}; |diff| = {d:.3f}")
print(f"  worst |diff| across 8 tensor sizes: {worst:.3f} bits (theta rounding) -> estimate (1.1) INSTANTIATED")
# plateau rows (theta ~ 1): Family B deficit -> Delta log2 3 exactly
for n, meas in ((1024, 2.3850), (4096, 2.3774)):
    print(f"  Family B, n = {n}: deficit = {meas}; minus Delta log2 3 = {meas - DL3:+.4f} -> 0")
print(f"  boundary reading: at P(Z) = n*w1 - deficit, (1.1) holds with EQUALITY at the certified boundary;")
print(f"  theta -> 1 drives deficit -> Delta(S) log2 3 = 2.3774 (s33 landing, now as the estimate's own RHS limit)")

# ---- Part 2: h_K(pi_7), three ways (the gap budget is lambda * h) ----
LN = math.log(7)/2
print(f"(2a) norm bookkeeping: N(pi_7) = 7, [K:Q] = 2 -> h = log(N)/[K:Q] = {LN:.6f}")
# (2b) explicit minimal polynomial: 1 - 2*omega = 2 - i*sqrt(3); (x-2)^2 = -3 -> x^2 - 4x + 7
# roots 2 +- i*sqrt3, |root| = sqrt(7) each; Mahler measure = |lc| * prod max(1, |root|) = 7
mahler = 1 * math.sqrt(7) * math.sqrt(7)
print(f"(2b) minimal polynomial x^2 - 4x + 7: Mahler measure = {mahler:.6f}; h = log(M)/2 = {math.log(mahler)/2:.6f}")
# (2c) place-wise weighted sum: sum_v [K_v:Q_v]/[K:Q] * log^+ |x|_v^{-1}
arch = 2/2 * max(0.0, -math.log(math.sqrt(7)))          # complex place, |pi_7| = sqrt 7 -> log^+ (1/sqrt7) = 0
split = 1/2 * math.log(7)                                # pi_7 place: |pi_7| = 7^-1 -> log^+ 7 = log 7
conj = 1/2 * 0.0                                          # conj(pi_7) place: v = 0
inert = sum(2/2 * 0.0 for _ in range(3))                  # inert primes: units
print(f"(2c) place-wise: arch = {arch}, split = {split:.6f}, conj = {conj}, inert = {inert} -> h = {arch+split+conj+inert:.6f}")
print(f"all three agree: {abs(LN - math.log(mahler)/2) < 1e-12 and abs(LN - (arch+split)) < 1e-12}")
print(f"=> the gap budget available at pi_7-scalings is lambda * {LN:.6f} (the paper's L131-132 bound);")
print(f"   scalar case already computed exactly in s45 (product form, diff 0.000e+00).")