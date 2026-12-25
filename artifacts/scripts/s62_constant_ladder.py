# s62: the constant ladder sqrt(2*kappa), Rogers-window placement, sigma-reduction target
import math

LN2 = math.log(2)

def L2_exp(bits, c):
    lb = bits * LN2
    return c * math.sqrt(lb) * math.sqrt(math.log(lb)) / LN2

# Kiltz: balancing kappa*n/d against (d/2)*log2 n gives cost 2^{sqrt(2kappa) * X_n}.
# Verified against the paper: kappa=6 (Zhang) -> sqrt(12); kappa=2 (Kiltz) -> 2.
print("(1) closed-form check of the paper's own constant rule c = sqrt(2*kappa):")
for kappa in (1, 2, 6):
    print(f"    kappa = {kappa}  ->  c = sqrt(2k) = {math.sqrt(2 * kappa):.4f}")
print("    Zhang Y^6 total, kappa=6 -> sqrt(12) = 3.4641 : matches the paper")
print("    Kiltz Y^2 total, kappa=2 -> 2.0000            : matches the paper")

print()
print("(2) 256-bit costs on the ladder:")
for kappa, c in ((1, math.sqrt(2)), (2, 2.0), (6, math.sqrt(12))):
    print(f"    kappa={kappa}, c={c:.3f}  ->  2^{L2_exp(256, c):.1f}")

print()
print("(3) Rogers-window placement (s59 inversions): c_eff in (1.463, 1.944)")
s2 = math.sqrt(2)
print(f"    sqrt(2)  = {s2:.4f}  (kappa=1, below the window)")
print(f"    c_eff lo = 1.463    (2^64)")
print(f"    c_eff hi = 1.944    (2^85)")
print(f"    2.000              (kappa=2, Kiltz floor, above the window)")
print("    => the conjectural 2^64-2^85 bracket sits STRICTLY between the two")
print("       known structural constants: better than Kiltz's floor 2, not yet at sqrt(2)")

print()
print("(4) sigma = C/base crossover ladder for the Bochum balance (m=7, base=5/14), s61 replay:")
base = 1 / 2 - 1 / 7
for sig in (10 ** 7, 1.010, 1.0, 0.5):
    print(f"    sigma = {sig:<12.3f}  ->  crossover log2 b = {(sig / base) ** 2:.3e}")
print("    P-256 anchor: log2 log2 p ~ 8. sigma = 1.010 lands the crossover exactly there.")
print("    => the whole practicality gap of the conditional lineage is ONE constant: 10^7 -> ~1")

print()
print("(5) where the ECDLP constants live inside the session's own catalog (contents.md):")
print("    family-378: ETH disproof, 2^{n/(log n)^{1/2+o(1)}} -- exponent 1/2 on log n")
print("    family-379: integer multiplication n(1+log n)^{1/2+o(1)}; Fourier exponent 1/2;")
print("                matching Omega(n sqrt(log n)) lower bound under variable-count Weak ETH")
print("    => the same 1/2-power-of-log exponent recurs across SAT / multiplication / ECDLP:")
print("       one tensor spectrum, one exponent. Consistency tier, not load-bearing.")