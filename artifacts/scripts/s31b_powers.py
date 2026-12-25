# s31b: tensor-power trial family — does the ATG firing region stabilize?
import math

# E (s30): 6 nonzeros of 72 positions in Z_6 x Z_6 x Z_2; one per automorphism.
# Powers: componentwise index sums mod dims. Brute-force verify n = 1..3, formula 6^n beyond.
Ez = [(i, i % 6, i % 2) for i in range(6)]   # 6 distinct positions (canonical representative)
def power_positions(base, k, dims=(6,6,2)):
    s = {(0,0,0)}
    for _ in range(k):
        s = {tuple((a+b) % d for a,b,d in zip(p, q, dims)) for p in s for q in base}
    return len(s)
for k in (1,2,3):
    got = power_positions(Ez, k)
    print(f"E^{k}: brute-force nonzero positions = {got}, formula 6^{k} = {6**k}, match = {got == 6**k}")
print("positions live in 6*6*2 = 72 slots per copy; D_Y for n copies = 72^n (all entries counted)")

# Threshold analysis
# Truncation Z keeping k of the 6^n support entries (b = 0, G = 0):
# residual ratio r = sqrt(1 - k/6^n); fires (alpha < 1) iff 1 + 3r < e (ln) or < 2 (log2).
r_star_ln = (math.e - 1) / 3
r_star_l2 = 1/3
f_star_ln = 1 - r_star_ln**2
f_star_l2 = 1 - r_star_l2**2
print(f"critical residual ratio: ln r* = {r_star_ln:.4f}; log2 r* = {r_star_l2:.4f}")
print(f"critical KEPT fraction f*: ln {f_star_ln:.4f}; log2 {f_star_l2:.4f}  (n-independent constants)")

w_copy = 1.5 * math.log2(6)
logD_copy = math.log2(72)
const = 1.5 * math.log2(3)
print(f"w per copy = {w_copy:.4f}; log D_Y per copy = {logD_copy:.4f}; Delta log 3 = {const:.4f}")

print(f"{'n':>2} {'6^n':>12} {'72^n':>18} {'k_min ln':>12} {'k_min log2':>12} {'w_n':>8} {'RHS@alpha->1':>13}")
for n in range(1, 9):
    sup = 6**n
    k_ln = math.ceil(f_star_ln * sup)
    k_l2 = math.ceil(f_star_l2 * sup)
    print(f"{n:>2} {sup:>12} {72**n:>18} {k_ln:>12} {k_l2:>12} {n*w_copy:>8.1f} {logD_copy*n + const:>13.1f}")

# scaled-copy family across all n: Z = copy / 2 (b=1), residual ratio 1/2 (scale-invariant)
a_ln = math.log(1 + 3*0.5)
a_l2 = math.log2(1 + 3*0.5)
for q in (64, 1024):
    b_val = 1/(1+q)
    print(f"scaled copy, b=1, q={q}: ln sum = {a_ln+b_val:.4f} ({'FIRES' if a_ln+b_val < 1 else 'vacuous'}); log2 sum = {a_l2+b_val:.4f} ({'FIRES' if a_l2+b_val < 1 else 'vacuous'})")
print("CONCLUSION: firing threshold in kept-fraction / scaled-copy alpha is n-INDEPENDENT (the region stabilizes);")
print("absolute kept counts grow ~ 0.67*6^n (ln) / 0.89*6^n (log2) while the wire floor grows only linearly, n*w.")
print("Caveats: P(Z) modelling and the log base are free parameters; one-copy checks do not reproduce the asymptotic o(n) machinery.")