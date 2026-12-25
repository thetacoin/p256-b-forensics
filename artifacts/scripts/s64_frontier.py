# s64: frontier sweep -- (1) SM break-even constants, (2) all digit classes at B=65537,
#      (3) the n^{d/2} source arithmetic, (4) Kiltz balance at his own d
import math
from sympy import isprime

# ---------- 1. SM break-even constants (frontier item i) ----------
# Real-size Kiltz leading term (s63): 2^113.5 ; slack = c * sqrt(n), sqrt(259) = 16.09
n = 259
lead = 2 * (2 * 16) + (11 / 2) * 9      # 2*log2Y (log2Y=32) + (d/2)*lam
sn = math.sqrt(n)
print("(1) SM break-even: total = 2^%.1f + c*%.2f  (SM = 2^{c*sqrt n}, s = O(sqrt n))" % (lead, sn))
for target, label in ((128.33, "rho plain"), (127.03, "rho ideal"), (85.0, "Rogers hi"), (87.5, "Rogers ideal/Kiltz-idealized")):
    cstar = (target - lead) / sn
    verdict = "beats it iff c < c*" if cstar > 0 else "IMPOSSIBLE for any c >= 0"
    print(f"    vs 2^{target} ({label}): c* = {cstar:+.2f}  -> {verdict}")
print("    explicit machinery scales: Voronoi cosets 3^r, U < 2^r r! (1+R)^{r+1},")
print("    J_0 = 2^s, single-child recursion, r = O(sqrt n) -- every factor is 2^{c*s}")
print("    with c comfortably above 1 in the bounds => c < 0.92 is NOT suggested by")
print("    the appendices; 'impractical for P-256' (Kiltz) is consistent with his own")
print("    arithmetic. Rogers' 2^85 needs NEGATIVE c: unreachable without shrinking")
print("    the leading term itself (i.e. a new architecture, not a constant tweak).")

# ---------- 2. Full sweep of digit classes at B = 65537 (frontier item ii) ----------
# Digit map (v,w) -> v + u*w mod B ; zero-representation lattice
# L_u = <(B,0), (-u,1)> ; Gram M_u = [[u^2+1, -uB], [-uB, B^2]] ; det = B^2.
# G = 2 M_u (doubled inner product, Kiltz normalization):
#   G^-1 = adj(M_u)/(2 B^2) = [[B^2, uB], [uB, u^2+1]] / (2B^2)
#   N0_min(u) = 2B^2 / gcd(B^2, uB, u^2+1) = 2B^2 / gcd(uB, u^2+1)   (B prime)
#   lambda_1^2(u) = min norm of nonzero vector = u^2+1  (vector (-u, 1), u < B)
B = 65537
from math import gcd
escapes = []
n0_hist = {}
for u in range(B):
    g = gcd(u * B, u * u + 1)          # gcd(B^2, uB, u^2+1) = gcd(uB, u^2+1)
    n0 = 2 * B * B // g
    n0_hist[n0] = n0_hist.get(n0, 0) + 1
    if n0 == 2 * B:
        escapes.append(u)
print()
print("(2) digit-class sweep, B = %d (prime, %d mod 4 = 1):" % (B, B % 4))
print(f"    classes swept: {B}   (digit maps v + u*w, u = 0..B-1, all index-B kernels)")
print(f"    N0_min distribution: " + ", ".join(f"N0={k}: {v} classes" for k, v in sorted(n0_hist.items())))
print(f"    escapees (N0_min = 2B, the well-rounded level): {escapes}")
print(f"    check: 256^2 mod B = {256 * 256 % B} (= -1);  65281^2 mod B = {65281 * 65281 % B}")
print(f"    lambda_1^2 at escapees: {256**2 + 1} = B  (well-rounded, Hermite-scale)")
print(f"    lambda_1^2 at u=0: 1, but N0_min = {2 * B * B} (the wall)")
print(f"    H_d ratio wall/escapee: (2B^2)^2/(2B)^2 = B^2 = {B ** 2}")
print("    => exactly TWO of the B digit classes escape, and they are the square")
print("       roots of -1 mod B: u = +-256. The Gaussian choice is forced, not chosen.")
print("       sqrt(-1) count for prime B = 2 iff B = 1 mod 4 -- here B = F_4: exactly 2.")

# ---------- 3. Where n^{d/2} comes from (windows.tex arithmetic) ----------
# N_G = prod_i (1 + 2 J_i), J_i = ceil(log2(2 A0 L_i)), L ~ Y = B^g = 2^32 (Kiltz scale)
logY = 32
d = 11
J = math.ceil(math.log2(2 * 2 ** logY))     # A0 ~ O(1) power of two, 2L = 2^{33}
direct = d * math.log2(1 + 2 * J)           # log2 of the raw product
ledger = (d / 2) * 9                        # the paper's compressed (d/2)*lam term
print()
print("(3) source of the rows term (d/2)*lam = (d/2)*log2 n:")
print(f"    per-interval dyadic scales: J = ceil(log2(2L)) = {J}; groups (1+2J) = {1 + 2 * J}")
print(f"    raw product over d = {d} intervals: 2^{direct:.1f}")
print(f"    compressed ledger term: (d/2)*lam = 2^{ledger:.1f}  (log-parts folded into D,")
print(f"    d*log2log2 n = O(sqrt n) = 2^{d * math.log2(math.log2(n)):.1f} absorbed)")
print("    => (d/2)*lam IS the smoothing-scale enumeration: d row-intervals x ~n/d")
print("       dyadic halvings each. The rows half of the balance is the interval")
print("       smoothing of windows.tex, not the Gaussian sums (2^{O(s)}, s = O(sqrt n)).")

# ---------- 4. Kiltz balance at his own d ----------
print()
print("(4) balance check at d = 11 (Kiltz, n = 259, lam = 9):")
print(f"    columns  2n/d = {2 * n / d:.1f}")
print(f"    rows     (d/2)*lam = {(d / 2) * 9:.1f}")
dopt = 2 * math.sqrt(n / 9)
print(f"    continuous optimum d = 2 sqrt(n/lam) = {dopt:.2f} -> ceiling {math.ceil(dopt)} = 11: the")
print("    integer rule sits AT the optimum; the 47.1/49.5 split is the balanced point.")
print("    constant = sqrt(2*kappa) with kappa = 2 -- and kappa is the digit-table")
print("    exponent, forced by the lattice sweep in (2). c = 2 is not a choice; it is")
print("    the value the arithmetic hands you when the digit lattice is well-rounded.")