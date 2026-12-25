# s65: (1) reproduce Zhang's weight example (shells.tex) by brute force
#      (2) close the kappa ladder  (3) radix/curve lattice mismatch
#      (4) quantum-strand arithmetic (2609.05625 + 2612.13694)
import math

# ---------- 1. The weight lemma at toy scale (shells.tex, Example) ----------
# A=2, B=5, h=2, N0=4B=20, H_h = floor(h*N0^2/12) = floor(2*400/12) = 66
A, B, h = 2, 5, 2
H = (h * (4 * B) ** 2) // 12
print("(1) shells.tex example: A=2, B=5, h=2")
print(f"    H_h = floor(h*(4B)^2/12) = {H}   (paper: 66)  match: {H == 66}")
# enumerate (v,w) in [-8,8]^4 : z = (v1+2w1 mod 5, v2+2w2 mod 5), R = v1^2+v2^2+w1^2+w2^2
counts = {}   # z -> {R: multiplicity}
rng = range(-8, 9)
for v1 in rng:
    for v2 in rng:
        for w1 in rng:
            for w2 in rng:
                z = ((v1 + A * w1) % B, (v2 + A * w2) % B)
                R = v1 * v1 + v2 * v2 + w1 * w1 + w2 * w2
                counts.setdefault(z, {}).setdefault(R, 0)
                counts[z][R] += 1
# claimed: label (0,0): (a0,a2,a66) = (1,0,0); every other label: (0,1,48)
ok_zero = counts[(0, 0)].get(0, 0) == 1 and counts[(0, 0)].get(2, 0) == 0 and counts[(0, 0)].get(66, 0) == 0
others = [(counts[z].get(0, 0), counts[z].get(2, 0), counts[z].get(66, 0))
          for z in counts if z != (0, 0)]
ok_others = all(t == (0, 1, 48) for t in others)
print(f"    zero label (a0,a2,a66) = (1,0,0): {ok_zero}")
print(f"    all {len(others)} other labels = (0,1,48): {ok_others}")
# the identity, exact: c0=1, c2=-15, c66=1/3, zero elsewhere; per-label sum c_j a_j(z)
from fractions import Fraction
cvec = {0: Fraction(1), 2: Fraction(-15), 66: Fraction(1, 3)}
all_ok = True
for z, jj in counts.items():
    s = sum(cvec.get(R, Fraction(0)) * m for R, m in jj.items())
    if s != 1:
        all_ok = False
        print(f"    label {z}: sum c_j a_j = {s}  (FAIL)")
print(f"    labels swept: {len(counts)} (= B^2 = 25)")
print(f"    exact identity sum_j c_j a_j(z) = 1 for ALL labels (Fraction arithmetic): {all_ok}")
print(f"    generic label by hand: 0*1 + (-15)*1 + (1/3)*48 = {-15 + 48/3}")

# ---------- 2. The kappa ladder, closed ----------
# kappa = (table exponent) x (levels). Table exponent in {2,4}: forced by the
# digit-lattice sweep (N0 = 2B -> B^2-scale tables ; N0 = 2B^2 -> B^4-scale).
# Levels in {1,2}: Kiltz absorbs place values ([cB^j]P = [c]([B^j]P)) -> g levels;
# Zhang's denominator expansion needs 2g levels (his (5.8), Prop 8.1).
LN2 = math.log(2)
def L2_exp(bits, c):
    lb = bits * LN2
    return c * math.sqrt(lb) * math.sqrt(math.log(lb)) / LN2
print()
print("(2) kappa ladder at 256 bits (idealized leading terms):")
rho = 128.33
for levels, tab in ((1, 2), (1, 4), (2, 2), (2, 4)):
    kappa = tab * levels
    c = math.sqrt(2 * kappa)
    cost = L2_exp(256, c)
    head = (rho - cost) / math.sqrt(259)
    tag = {(1, 2): "Kiltz (g levels, B^2 table)", (1, 4): "single-variable digit (wall)",
           (2, 2): "2g-level expansion, well-rounded table", (2, 4): "2g levels + wall"}[(levels, tab)]
    print(f"    levels={levels}, table=B^{tab}: kappa={kappa}, c=sqrt(2k)={c:.3f} -> 2^{cost:.1f}"
          f"   [{'below rho' if cost < rho else 'above rho'}; slack headroom c* = {head:+.2f}]  ({tag})")
print(f"    rho references: 2^128.33 plain. Minimum rung c=2 has the only real headroom (+2.53);")
print(f"    Rogers' window c_eff in (1.46, 1.94) is BELOW every rung: unreachable on this ladder.")

# ---------- 3. Two-lattice mismatch (why meet-in-the-middle does not pay) ----------
# Digit-weight lattice: residues mod B = arad^2+1, arad = 2^m -> tied to powers of 2.
# Theta lattice: l-torsion of E^4, l a 256-bit prime (curve invariant).
Bk = 65537
print()
print("(3) radix vs curve lattices (B = 65537 = 2^16+1):")
print(f"    2^16 mod B = {pow(2, 16, Bk)} = B-1 = -1 (mod B): the radix is a power-of-two artifact")
o = 1
while o <= 64:
    if pow(2, o, Bk) == 1:
        break
    o += 1
print(f"    ord_2(B) = {o}   (2^32 = 1 mod B)")
p = 2**256 - 2**224 + 2**192 + 2**96 - 1
print(f"    P-256 field: p mod B = {p % Bk}")
print(f"    B^g = Y = 2^32 (chosen radix scale) vs l ~ 2^256 (curve order, prime):")
print("    no shared translation group -- digit weights live mod B-powers, theta")
print("    arguments live on l-torsion of E^4. Shifted-argument re-evaluation costs")
print("    a full inner sum (T = D*Y^2*n^{d/2}), so a birthday split multiplies the")
print("    leading term by sqrt(l)/... -- the MITM gain never attaches. The known")
print("    exits (Chai-Fan sqrt6, Miller j=0) are GROUP-side automorphisms; P-256 has")
print("    none (section 48: c4 = 144 != 0, j != 0, j != 1728).")

# ---------- 4. Quantum strand ----------
print()
print("(4) quantum strand (Tier B numbers, arithmetic checked):")
days257 = 25.7 * 86400
print(f"    2609.05625 (9 Sep 2026, ePrint 2026/1916): secp256k1 Shor in ~25.7 days,")
print(f"    19,397 qubits, fault-tolerant trapped ion. 25.7 days = {days257:.3e} s.")
print(f"    2612.13694 (8 Dec 2026, Khattar/Zalcan/Epera/Babbush/Gidney): 13 quantumly")
print(f"    networked or 37 classically networked machines -> ~21 s post-key latency.")
print(f"    speedup fleet-vs-single: {days257 / 21:.3e} x (networking + clock architecture).")
print(f"    Bitcoin on-spend success: ~61% -> ~96%; Ethereum on-spend first time.")
print(f"    consistency: 21 s << 600 s block time; 96% (not 100%) implies the residual")
print(f"    is entanglement/setup overhead, not compute -- the paper's own framing.")
print("    chronology: Sep quantum numbers -> Dec 1 NSA advisory -> Dec 8 fleet paper")
print("    -> Dec 13-16 classical preprints. The QUANTUM strand was already operational")
print("    a month before the advisory; the classical 'cooked' claim is the surprise half.")

# ---------- 5. Where both strands leave N ----------
print()
print("(5) N's seat: the quantum attack reads the group law (Shor on E); the classical")
print("    one reads the field size and the digit lattices. Neither reads b. Carrier in")
print("    both strands: 256-bit group order. Verdict unchanged.")