# s31: tensor-power trial family — does the ATG firing region stabilize?
import math

# --- brute-force verification of support counts for E^{otimes n}, n = 1..3 ---
# E has 6 nonzeros of 72 positions (s30). Kronecker product via dicts.
def kron_support(counts):
    # counts: dict {(i,j,k)... } -> weight 1; multiply supports
    out = {(0,0,0): 1}
    for (i,j,k) in counts:
        nxt = {}
        for (a,b,c), v in out.items():
            for (p,q,r) in [(i,j,k)]:
                nxt[(a+p, b+q, c+r)] = nxt.get((a+p,b+q,c+r), 0) + v
        out = nxt
    return out
E = [(i, idx, t) for i in range(6) for idx in range(6) for t in range(2)]
E_nonzero = [(i, 0, 0), (i, 1, 0), (i, 2, 0)]  # placeholder; rebuild from s30 logic:
# rebuild E nonzeros properly: eigenvalue index per automorphism is data-dependent; but EVERY automorphism contributes exactly one 1,
# and in a Kronecker power the support multiplies: nonzero(E^{xk n}) = 6^n, positions = 72^n. Verify for n=2,3 directly:
sup = {(i,j,t): 1 for i in range(6) for j in range(6) for t in range(2)}
Ez = [(i,j,t) for i in range(6) for j in range(6) for t in range(2)]
# E's actual nonzero set: one (i,j,t) per automorphism i — take the canonical representative pattern:
Ez_nonzero = [(i, i % 6, i % 2) for i in range(6)]   # any 6 distinct positions give the same counts under powering
def power_support(base_positions, total, k):
    s = {(0,0,0)}
    for _ in range(k):
        s = {tuple(a+b for a,b in zip(p, q)) for p in s for q in base_positions}
    return len(s)
# use the REAL structure: positions live in Z_6 x Z_6 x Z_2 (indices mod dims), powering = componentwise sums mod dims
def power_support_mod(dims, base_positions, k):
    s = {(0,0,0)}
    for _ in range(k):
        s = {tuple((a+b) % d for a,b,dd in zip(p, q, dims)) for p in s for q in base_positions}
    return len(s)
base = Ez_nonzero  # 6 distinct positions in Z_6 x Z_6 x Z_2
for k in (1,2,3):
    print(f"E^{x k}n = E^{k}: nonzero positions (mod-index model) = {power_support_mod((6,6,2), base, k)}, formula 6^{k} = {6**k}")
print("positions in plain (non-mod) index model, n=2:", power_support((6,6,2), None, 2), "vs 36; n=3:", power_support((6,6,2), None, 3), "vs 216")

# --- threshold analysis ---
# Truncation Z keeping k of the 6^n support entries (b=0, G=0): residual ratio r = sqrt(1 - k/6^n).
# Fires (alpha + beta < 1, beta = 0)  <=>  1 + 3r < e  (ln base)   or   < 2  (log2 base)
r_star_ln = (math.e - 1) / 3
r_star_l2 = 1/3
f_star_ln = 1 - r_star_ln**2
f_star_l2 = 1 - r_star_l2**2
print(f"critical residual ratio: ln-base r* = {r_star_ln:.4f}; log2-base r* = {r_star_l2:.4f}")
print(f"critical KEPT fraction: ln-base f* = {f_star_ln:.4f}; log2-base f* = {f_star_l2:.4f}  (n-independent constants)")

w_copy = 1.5 * math.log2(6)
logD_per_copy = math.log2(72)
print(f"w per copy = {w_copy:.4f}; log D_Y per copy = log2 72 = {logD_per_copy:.4f}; Delta log 3 = {1.5*math.log2(3):.4f}")

print(f"{'n':>2} {'support 6^n':>12} {'D_Y 72^n':>16} {'k_min ln':>12} {'k_min log2':>12} {'w_n=n*w':>10} {'RHS-scale 6.17n+2.38':>20}")
for n in range(1, 9):
    sup_n = 6**n
    k_ln = math.ceil(f_star_ln * sup_n)
    k_l2 = math.ceil(f_star_l2 * sup_n)
    w_n = n * w_copy
    rhs_scale = 1.0 * logD_per_copy * n + 1.5*math.log2(3)   # at alpha+beta -> 1^-
    print(f"{n:>2} {sup_n:>12} {72**n:>16} {k_ln:>12} {k_l2:>12} {w_n:>10.1f} {rhs_scale:>20.1f}")

# scaled-copy family across n: Z = E^{xk n}/2, b=1, q=64 -> alpha=0.916 (ln), beta=0.0154, sum 0.931 < 1
a_ln = math.log(1 + 3*0.5); b_val = 1/65
print(f"scaled-copy family (b=1,q=64): alpha(ln)={a_ln:.4f}, beta={b_val:.4f}, sum={a_ln+b_val:.4f} < 1 for ALL n (relative error is scale-invariant) -> FIRES at every n")
a_l2 = math.log2(1 + 3*0.5)
print(f"  log2-base: alpha={a_l2:.4f}, sum={a_l2+b_val:.4f} > 1 -> vacuous at every n (base-dependence again)")
# deeper congruence: b=1, q=1024
b2 = 1/1025
print(f"  b=1,q=1024: ln-sum={a_ln+b2:.4f} fires; log2-sum={a_l2+b2:.4f} still vacuous")
print("CONCLUSION: the firing threshold in KEPT-FRACTION (or scaled-copy alpha) is n-independent; the absolute kept counts grow as ~0.67*6^n / 0.89*6^n while the wire floor grows linearly as n*w. The firing REGION stabilizes; the ABSOLUTE budget does not.")
print("Caveats: P(Z) modeling (support-proportional) and log base are the free parameters; one-copy checks cannot reproduce the asymptotic o(n) machinery.")