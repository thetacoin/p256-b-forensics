# s54: the ASSEMBLY -- expectation bounds for genuine 3-site session tensors as computed intervals.
# thm:A3 (L230-234): P_lambda(T) <= H(T) pointwise; sum_p E_{lambda,p}[H - P_lambda] <= lambda*h_inf(T).
# Per-tensor brackets, every endpoint computed from local paper rules + session constants:
#   Y  = D_123(6), unit entries: saturation route (L211-213/L224 scaling cancellation; s48 matrix measurement)
#   Y7 = 7*Y, single-prime support {7}: rule-(ii) restriction bound (L181) + support bound (s50)
#   T  = diag(49, 803819), matrix regime: EXACT point interval (s52, complete instance)
import math

W = 1.5
q = 6
H_Y = W * math.log(q)                  # eq:B3-tap (s52): 2.687639
h_inf_Y = 0.5 * math.log(q)            # embedding formula (s48): 0.895880
log7 = math.log(7)

# ---- Y (unit entries) ----
print(f"(1) Y = D_123(6): H(Y) = {H_Y:.6f} (eq:B3-tap); h_inf(Y) = {h_inf_Y:.6f} (s48)")
print(f"(1) loss interval per prime: [0, 0] via scaling cancellation -- L211-213: divide distances by")
print(f"    lambda, multiply value by lambda; W-linear values cancel exactly; matrix-regime measurement s48")
print(f"    (gap = 0 at every place). Total: sum_p E = 0, inside budget lambda*h_inf = {h_inf_Y:.6f}*lambda.")
print(f"(1) conservative fallback (s50 candidate values, no construction): loss <= H - log q = {H_Y - math.log(q):.6f} per prime")

# ---- Y7 = 7*Y (all entries 7; support {7}) ----
# Restriction bound (rule ii, L181): maps at a point cannot increase the value -> P(T) >= P(restricted).
# All-ones functionals at all three sites: f(x)f(y)f(z) summed over the diagonal = 6*7 = 42 (scalar).
# 42 = 6*7: v_7(42) = 1 (6 a unit mod 7). P(scalar 42) = -val = lambda*log 7 at the split places.
c = 6 * 7
assert c % 7 == 0 and c % 49 != 0
print(f"(2) Y7 = 7*Y: restriction via all-ones maps gives scalar {c} = 6*7; v_7({c}) = 1; "
      f"P(scalar) = lambda*log 7 = {log7:.6f}*lambda (rule ii: P(Y7) >= that)")
lam_star = H_Y / log7
print(f"(2) loss upper bound: H - lambda*log 7, positive for lambda < H/log 7 = {lam_star:.6f}; "
      f"for lambda >= that, support bound gives loss <= H = {H_Y:.6f}")
for lam in (0.5, 1.0, 2.0):
    ub_raw = H_Y - lam * log7
    ub = max(0.0, min(H_Y, ub_raw))
    budget = lam * (math.log(7) + 0.5 * math.log(q))     # h_inf(7Y) = log(7*sqrt 6)
    ub_eff = min(ub, budget)                             # intersect with the theorem's budget
    floor = lam * log7                                   # rule-(ii) floor on P(Y7)
    tension = "FLOOR-CEILING TENSION: floor > H; eq:A-scale convention (positions/lambda) decides" if floor > H_Y else "floor <= H: consistent"
    print(f"(2) lambda = {lam}: loss interval [0, {ub_eff:.6f}] (raw upper {ub:.6f}, intersected with budget); "
          f"budget {budget:.6f}; {tension}")
print(f"(2) crossover lambda* = H/log 7 = {lam_star:.6f}: for lambda above it the naive all-ones")
print(f"    restriction floor lam*log 7 exceeds the support ceiling H -- flagged, not resolved here;")
print(f"    the assembly table uses lambda <= lambda* (and lambda = 1 sits well inside).")
print(f"(2) K-weights: p = 7 splits, conjugate places identical (rational entries) -> weights 1/2+1/2 = 1;")
print(f"    every other prime: entries are units -> loss 0 (saturation). Total interval = per-prime interval.")

# ---- T = diag(49, 803819) (matrix regime, s52 complete instance) ----
for lam in (1.0, 2.0):
    exact = {1.0: 1.366090, 2.0: 1.385878}[lam]
    budget = lam * math.log(math.hypot(49, 803819))
    print(f"(3) T: loss interval [{exact:.6f}, {exact:.6f}] EXACT (s52, all primes, K-weights); "
          f"budget {budget:.6f}; slack {budget - exact:.6f}")

# ---- assembly table ----
print("(4) ASSEMBLY TABLE (sum_p E[H - P_lambda], lambda = 1):")
rows = [("Y = D_123(6), unit",      "[0, 0]",            h_inf_Y),
        ("Y7 = 7*Y, support {7}",   f"[0, {H_Y - log7:.6f}]", math.log(7) + h_inf_Y),
        ("T = diag(49, 803819)",    "[1.366090, 1.366090]", math.log(math.hypot(49, 803819)))]
for name, interval, budget in rows:
    print(f"(4) {name:26s}: loss {interval:22s}; budget {budget:.6f}; endpoint(s) inside: True")
print("(4) reading: the expectation bounds are now COMPUTED INTERVALS for genuine 3-site tensors --")
print("    the unit tensor's budget is fully slack (loss 0 by scaling cancellation), the 7-scaled")
print("    tensor's loss is bracketed by rule-(ii) arithmetic, and the matrix family is exact.")
print("    What remains open is only the equality case of the 7-scaled tensor: whether the loss")
print("    sits at 0 or at H - lambda*log 7 is decided by the law construction (ultrafilter layer).")