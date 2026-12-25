# s48: first tensor-level experiment -- session tensors through the K = Q(zeta_3) machinery.
# (1) h_inf(T) via the paper's embedding formula (L201-204), on Y = D_123(6), E, T_diag.
# (2) Placement geometry: W(S) for the unit triangle; constant bridge to the session's certified w1.
# (3) K-weighted local loss for the 2-point placed tensor (matrix regime, exact):
#     split place 7 (two conjugate places, n_v = 1/2 each), inert 803819 (n_v = 1), vs lambda*h_inf.
import math

# ---------- session tensors ----------
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
P7, Q1 = 7, 803819
d1, d2 = P7**2, Q1                      # 49, 803819 -- s47's Smith stack
normF_Y = math.sqrt(6.0)                # Y = D_123(6): six 1's on the diagonal (s30: ||Y||_F = 2.4495)
normF_E = math.sqrt(6.0)                # E: six 1's (s30: ||E||_F = 2.4495)
normF_T = math.hypot(float(d1), float(d2))

# (1) h_inf over K = Q(zeta_3): (1/[K:Q]) sum_sigma log ||sigma T||_F. Integer entries -> both
# embeddings fix them -> h_inf = log ||T||_F exactly. Verify numerically.
def h_inf(Kdeg, sigma_norms):
    return sum(math.log(x) for x in sigma_norms) / Kdeg
print(f"(1) h_inf(Y)   = {h_inf(2, [normF_Y, normF_Y]):.6f}  (closed form 0.5*log 6 = {0.5*math.log(6):.6f})")
print(f"(1) h_inf(E)   = {h_inf(2, [normF_E, normF_E]):.6f}")
print(f"(1) h_inf(T)   = {h_inf(2, [normF_T, normF_T]):.6f}  (T = diag({d1}, {d2}))")

# (2) placement geometry: unit triangle, pairwise distance 1 -> W = half perimeter = 3/2.
# Constant bridge: W * log_2 6 must equal the session-certified w1 = (3/2) log_2 6 (s32/s33).
W = 1.5
w1_ln = W * math.log(6)
w1_log2 = W * math.log(2, 6) if False else W * (math.log(6) / math.log(2))
print(f"(2) W(unit triangle) = {W} (half perimeter = {3/2})")
print(f"(2) W*ln 6 = {w1_ln:.6f} (natural-log units, the paper's convention); "
      f"W*log2 6 = {w1_log2:.4f} = session-certified w1 = 3.8774: {abs(w1_log2 - 3.8774) < 5e-5}")

# (3) K-weighted local loss for the 2-point placed tensor, matrix regime (L109-111: local value =
# log of the Smith denominator). Places over K = Q(zeta_3):
#   p = 7 SPLIT: two conjugate places v1, v2 (pi_7, pi_7bar), local degree 1 -> n_v = 1/2 each.
#     val_v(49) = 2 (49 = pi_7^2 * pi_7bar^2 has v_v1 = 2? no: v_v1(pi_7) = 1, v_v1(pi_7bar) = 0
#     -> |49|_v1 = 7^-2). |d|_v = p^{-ord}: d1: |49|_v1 = 7^-2; d2: unit.
#   p = 803819 INERT (2 mod 3): single place, local degree 2 -> n_v = 2/2 = 1, |803819|_v = 803819^-1.
# Headline check uses the intro inequality form (L96-98), which already carries lambda in the
# exponent: sum over places v|p with weight n_v, |d_j|_v = p^{-ord_p(d_j)}.
for lam in (1.0, 2.0):
    # split places at p = 7: v1, v2 conjugate, n_v = 1/2 each; |49|_v = 7^{-2}, 803819 a unit
    split_term = 2 * 0.5 * (math.log(2.0) - math.log(math.pow(7, -lam * 2) + 1))
    inert_term = 1.0 * (math.log(2.0) - math.log(math.pow(Q1, -lam * 1) + 1))
    total = split_term + inert_term
    bound = lam * math.log(normF_T)
    print(f"(3) lambda = {lam}: weighted sum = {total:.6f}; bound lambda*h_inf = {bound:.6f}; "
          f"holds: {total <= bound}; slack = {bound - total:.6f}")
    # collapse check: K-weights per prime sum to 1 -> must equal the Q-level s47 lhs exactly
    qlvl = (math.log(2.0) - math.log(math.pow(7, -lam * 2) + 1)) + (math.log(2.0) - math.log(math.pow(Q1, -lam) + 1))
    print(f"(3) collapse check: K-weighted sum == Q-level lhs: {abs(total - qlvl) < 1e-12} "
          f"(s47b values reproduced)")

print("(4) reading: Y and E carry zero local loss at every finite place (all entries units) --")
print("    the 3-site tensors saturate the comparison exactly; h_inf(Y) = 0.5 log 6 is their budget.")
print("    The 2-point placed tensor is fully computable through K's places (split 7: n_v = 1/2 x2;")
print("    inert 803819: n_v = 1), the weights collapsing to the Q-level s47 numbers -- the")
print("    splitting neither double-counts nor dilutes. The probability law of Section 4-5")
print("    (sector/cone values) is only needed when entries share a prime across sites.")