# s32: the certified threshold — base fixed at 2 by three independent mirrors
# Conventions (Tier B): main.tex proof "at radix 2"; Math Digest "logarithms to base 2";
# arXiv 2612.21913: alpha = log2(1+3 eps). Book corroboration: "alpha < 1 implies eps < 1/3".
import math

# --- 1. Exact premise boundary, truncation family Z keeps k of s support entries ---
# residual ratio r = sqrt((s-k)/s); premise log2(1+3r) < 1  <=>  1+3r < 2  <=>  r < 1/3
#  <=>  (s-k)/s < 1/9  <=>  k/s > 8/9.  EXACT: f* = 8/9.
f_star = 8/9
print("certified kept-fraction threshold: f* = 8/9 =", f_star)

# entry-level verification, base 2, n = 2, 4, 8 (s = 6^n divisible by 9 for n >= 2)
for n in (2, 4, 8):
    s = 6**n
    k_b = 8*s//9            # equality case: r = 1/3, alpha = log2(2) = 1 -> premise FAILS (strict <)
    for k in (k_b, k_b + 1):
        r = math.sqrt((s - k)/s)
        a = math.log2(1 + 3*r)
        print(f"n={n}: k={k} ({'boundary' if k==k_b else 'boundary+1'}) alpha={a:.6f} -> {'vacuous at equality' if a>=1 else 'FIRES'}")
print("=> certified firing set is k/s > 8/9 STRICTLY; k = 8s/9 is exactly the vacuity line (alpha = 1.000000).")

# --- 2. Certified surface with the divisibility budget: fires iff alpha < 1 - beta ---
# 1 + 3r < 2^{1-beta}  <=>  r < (2^{1-beta} - 1)/3  <=>  f > 1 - ((2^{1-beta}-1)/3)^2
def f_star_of_beta(beta):
    return 1 - ((2**(1-beta) - 1)/3)**2
for beta in (0.0, 1/65, 2/258, 0.5, 0.9):
    print(f"beta = {beta:.6f}: certified f*(beta) = {f_star_of_beta(beta):.6f}")
print("f*(beta) INCREASING in beta: the congruence budget EXPENSIVE-izes the approximation room (more kept fraction required).")

# --- 3. Full inequality re-evaluated in the CERTIFIED base only (s30 trial family) ---
wY = 1.5 * math.log2(6); logD = math.log2(216); DeltaL3 = 1.5*math.log2(3)
def trial(name, ratioL, b, q, P_Z):
    a = math.log2(1 + 3*ratioL); beta = b/(b+q); th = 1 - a - beta
    lhs = th*(wY - P_Z) if th > 0 else None
    rhs = (a+beta)*1.0*logD + DeltaL3
    print(f"{name:30s} alpha={a:.4f} beta={beta:.4f} theta={th:+.4f}"
          + (f"  LHS={lhs:.3f} <= RHS={rhs:.3f} -> {lhs<=rhs}" if th>0 else "  (vacuous)"))
trial("Z = 0 (book: eps >= 1)", 1.0, 0, 1, 0.0)          # expect alpha = 2.0000 exactly
trial("Z = one diagonal entry", math.sqrt(5/6), 0, 1, (1.0*math.log2(6))/3)
trial("Z = Y/2, b=1 q=64", 0.5, 1, 64, wY)
trial("Z = Y exact, b=0 q=64", 0.0, 0, 64, wY)
trial("Z = Y/4, b=2 q=256", 0.25, 2, 256, wY)
print("book cross-check: Z=0 forces eps >= 1 hence alpha >= log2(4) = 2.0000; s30/s32 both give exactly 2.000.")

# --- 4. Book's theta>0 => Z != 0, quantified on this family ---
# Z = 0 with G in 2^q Z: every unit entry differs from a 2^q-multiple by >= 1 -> eps >= 1.
# alpha >= 2 > 1 for ANY b,q: the vacuity is structural, not a parameter choice.
print("structural vacuity: Z=0 -> alpha >= 2 for every (b,q); no choice of congruence budget can rescue Z=0.")

# --- 5. n-copy certified floors (base 2 throughout) ---
w_copy = 1.5*math.log2(6)
for n in (64, 256):
    print(f"n={n}: n*w(Y) = {n*w_copy:.1f} bits 3-site wire floor (unchanged; base-2 is the paper's own unit)")
print("CONCLUSION: with the base fixed at 2 by source, the certified threshold is EXACT: f* = 8/9 (beta=0),")
print("f*(beta) = 1 - ((2^{1-beta}-1)/3)^2 in general. The log-base ambiguity of s30/s31 is dissolved;")
print("the log2 column of s31 (6, 32, 192, 1152, ...) IS the certified column, shifted +1 for strictness.")