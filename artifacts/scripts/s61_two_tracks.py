# s61: two-track probe -- (A) constant leverage on the Bochum-style balance; (B) L-shape tables, split algebra, naming-pattern consistency
import math

# ---------- (A) Track 1: constant leverage ----------
# Bochum sec 1.4 balance (m = 7): b/m + C*b/sqrt(log2 b) = b/2  =>  C/sqrt(log2 b) = 1/2 - 1/m
m = 7
base = 1 / 2 - 1 / m            # 5/14
C_now = 10 ** 7
print("(A) m = 7, base = 1/2 - 1/m =", f"{base:.4f}", "(= 5/14). Crossover: log2 b = (C/base)^2")
for C in (10**7, 10**6, 10**5, 10**4, 10**3, 100, 10):
    print(f"    C = {C:>10}  ->  log2 b = {(C / base) ** 2:.3e}")
C_needed = base * math.sqrt(8)   # cross at log2 b = 8 (P-256: log2 log2 p ~ 8)
print(f"    C needed to cross at log2 b = 8: {C_needed:.3f}  -- reduction factor from 10^7: {C_now / C_needed:.2e}")
b = 256
print(f"    relation cost at b = 256, C = 10^7: 2^{b / m + C_now * b / math.sqrt(math.log2(b)):.2f}  (audit anchor: 2^905,096,716.49)")

LN2 = math.log(2)

def L_exp(bits, c, shape=2):
    lb = bits * LN2
    if shape == 2:   # L[1/2, c] = exp(c sqrt(ln b) sqrt(ln ln b))
        return c * math.sqrt(lb) * math.sqrt(math.log(lb)) / LN2
    return c * lb ** (1 / 3) * math.log(lb) ** (2 / 3) / LN2   # L[1/3, c]

# ---------- (B) Track 2: shape tables ----------
c_nfs = (64 / 9) ** (1 / 3)
print()
print(f"(B) L-exponent tables, cost = 2^exp, field sizes in bits   (NFS-like c = {c_nfs:.3f})")
print("bits | L[1/2,1]  L[1/2,2]  L[1/3,1]  L[1/3,1.923]")
for b in (256, 384, 521):
    row = [L_exp(b, 1.0), L_exp(b, 2.0), L_exp(b, 1.0, 3), L_exp(b, c_nfs, 3)]
    print(f"{b:4d} | {row[0]:7.1f} {row[1]:7.1f} {row[2]:7.1f} {row[3]:7.1f}")

# ---------- (C) naming-pattern consistency: what constant would L[1/3] need to SPARE 384/521? ----------
print()
print("(C) L[1/3] stays at/above 2^128 only if c >= 128 / L_exp(b,1,3):")
for b in (256, 384, 521):
    c_req = 128 / L_exp(b, 1.0, 3)
    print(f"    {b} bits: c >= {c_req:.2f}   (NFS-like c = 1.923 puts it at 2^{L_exp(b, c_nfs, 3):.1f})")
print("    => small-constant L[1/3] hits EVERY size <= 521; the observed pattern (256 hit / 384 spared)")
print("       is consistent with L[1/2]-shape at c_eff ~ 1.5-2, NOT with NFS-like L[1/3]")

# ---------- (D) split algebra: where a 1/3 lever would attach ----------
print()
print("(D) Two-sided split algebra: cost(t) = max(B^{k t}, B^{1-t}); optimum t* = 1/(k+1):")
for k in (1, 2, 3):
    t = 1 / (k + 1)
    print(f"    k = {k} (algebraic gain): t* = {t:.4f}, balanced cost B^{k * t:.4f} = B^{1 - t:.4f}")
print("    k = 1: pure search/birthday balance -> exponent 1/2 (the wave's shape; rho itself is sqrt-balance)")
print("    k = 2: a QUADRATIC algebraic side (norm forms in NFS; quadratic exponents in theta/Tate sums)")
print("           -> split parameter 1/3 -- the shape L[1/3] would require")
print("    candidate attachment in the December constructions: Zhang's Tate-parametrization step,")
print("    where 'the exponents become quadratic' -- the only degree-2 structure in the lineage (lead, not proof)")