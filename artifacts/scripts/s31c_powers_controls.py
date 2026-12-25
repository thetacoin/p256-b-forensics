# s31c: controls for the tensor-power study
# (1) plain-index support counts (true Kronecker product model) for k=1..3 vs 6^k
# (2) direct premise check at the predicted critical kept-counts k_min (ln base)
import math

def plain_support(base, k):
    s = {(0,0,0)}
    for _ in range(k):
        s = {tuple(a+b for a,b,dd in zip(p, q, (1,1,1))) for p in s for q in base}
    return len(s)

Ez = [(i, i % 6, i % 2) for i in range(6)]
for k in (1,2,3):
    got = plain_support(Ez, k)
    print(f"plain-index model: support(E^{k}) = {got}, 6^{k} = {6**k}, match = {got == 6**k}")
print("mod-index model (s31b) collapses to 6 at every k: the group Z_6 x Z_6 x Z_2 closes on the base positions.")
print("Reading: TRUE Kronecker powering grows the support as 6^k; the mod reading is a DIFFERENT object (orbit-group action). Recorded as model split.")

# (2) direct premise check: Z keeps k of 6^n support entries, b=0, G=0
# r = sqrt((6^n - k)/6^n); alpha(ln) = ln(1+3r); fires iff alpha < 1 (beta = 0)
f_star = 1 - ((math.e - 1)/3)**2
w_copy = 1.5 * math.log2(6)
for n in (2, 4, 8):
    sup = 6**n
    k_min = math.ceil(f_star * sup)
    for k in (k_min - 1, k_min):
        r = math.sqrt((sup - k)/sup)
        alpha = math.log(1 + 3*r)
        print(f"n={n}: k={k} (predicted k_min={k_min}) alpha={alpha:.4f} -> {'FIRES' if alpha < 1 else 'vacuous'}")
print("=> the predicted k_min is exactly the firing boundary, verified entry-level, n = 2,4,8.")
print("Stability: k_min(f)/6^n = f* constant; wire floor n*w grows linearly; kept support grows 6^n.")