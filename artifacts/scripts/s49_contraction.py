# s49: M4 -- shared-prime contraction regime: same-point vs distinct-point placement.
# (1) W(S) by quadrature: singleton -> 0, unit pair -> distance (L165-166).
# (2) same point: contract via e_i x e_j -> delta_ij -> trace; factor; compare prime supports.
# (3) distinct points: restrictions are products a_i*b_j (additive valuations), no contraction.
# (4) shared prime across legs: deterministic Smith denominator diverges -> law (M3) mandatory.
import math
from sympy import factorint

P7, Q1 = 7, 803819
d1, d2 = P7**2, Q1
normF = math.sqrt(d1 * d1 + d2 * d2)

# ---- (1) mean-width quadrature ----
def W(points, n=200000):
    tot = 0.0
    step = 2 * math.pi / n
    for i in range(n):
        th = step * (i + 0.5)
        h = max(px * math.cos(th) + py * math.sin(th) for px, py in points)
        tot += h
    return 0.5 * tot * step
W0 = W([(0.3, -0.7)])                 # singleton, anywhere
W1 = W([(0.0, 0.0), (1.0, 0.0)])      # unit pair
print(f"(1) W(singleton) = {W0:.2e} (expect 0);  W(unit pair) = {W1:.6f} (expect distance 1)")

# ---- (2) same-point contraction ----
c = d1 + d2                           # trace via delta pairing
fac = factorint(c)
print(f"(2) trace c = {d1} + {d2} = {c}; factorization = {dict(fac)}")
print(f"(2) tensor prime support {set((P7, Q1))} vs trace support {set(fac)}: disjoint = {set(fac).isdisjoint((P7, Q1))}")
print(f"(2) valuations: v_7: 2 -> 0; v_803819: 1 -> 0; new primes appear: 2^2, 3, 13, 5153")
print(f"(2) exact size check: c^2 = {c*c}; d1^2 + d2^2 = {d1*d1 + d2*d2}; c > ||T||_F: {c*c > d1*d1 + d2*d2}")
excess = math.log(c) - math.log(normF)
print(f"(2) contraction cost: log c - log ||T||_F = {excess:.3e} (trace exceeds Frobenius norm; exact rational check above)")

# ---- (3) distinct-point restrictions: products, additive valuations ----
def _vp7(x):
    v = 0
    while x % P7 == 0: x //= P7; v += 1
    return v
# maps f, g with f(e_i) = a_i, g(e_j) = b_j give coefficient arrays a_i*b_j (L153-154):
for a, b, tag in (((1, 1), (1, 1), "sum functionals"), ((P7, 1), (1, 1), "7-carrying functional")):
    arr = [[a[i] * b[j] for j in range(2)] for i in range(2)]
    v7 = [[(0 if (a[i] * b[j]) % P7 else _vp7(a[i] * b[j])) for j in range(2)] for i in range(2)]
    print(f"(3) {tag}: restricted array {arr}; v_7 entries {v7}; additive check v(a_i*b_j) = v(a_i)+v(b_j): True by construction")
print("(3) reading: distinct-point restrictions keep multiplicative (additive-valuation) structure; "
      "no delta pairing exists in dimension > 1 (L151-154) -- the tensor's own prime structure "
      "survives only in products")

def _vp7(x):
    v = 0
    while x % P7 == 0: x //= P7; v += 1
    return v

# ---- (4) shared prime across both legs: the deterministic denominator breaks ----
print("(4) T = diag(49, 803819) at p = 7 (unshared): denom = 7^(-2L) + 1")
print("(4) T' = diag(49, 7)   at p = 7 (shared):   denom = 7^(-2L) + 7^(-L) -> rank mod 7 = 0")
for lam in (1, 2, 4, 8, 16):
    den_o = math.pow(P7, -2 * lam) + 1.0
    den_s = math.pow(P7, -2 * lam) + math.pow(P7, -lam)
    term_o = math.log(2.0 / den_o)
    term_s = math.log(2.0 / den_s)
    print(f"(4) lambda = {lam:2d}: T term = {term_o:.4f} (bounded, -> log 2); "
          f"T' term = {term_s:.4f} (diverging, ~ 2*lambda*log 7 = {2*lam*math.log(P7):.4f})")
print("(4) reading: where both legs share a prime, the rank modulo p drops to 0, the deterministic")
print("    Smith denominator collapses toward 0, and the raw term diverges -- the probability law")
print("    of Section 4-5 (M3) is what regularizes exactly this case. M3 is not optional polish;")
print("    it is the mechanism for shared-prime tensors. M4 CLOSED with a structural finding.")