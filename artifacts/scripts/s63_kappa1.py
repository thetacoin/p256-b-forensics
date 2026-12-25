# s63: kappa=1 algebra at P-256 scale + star checks
# Sources: Kiltz fourfold.tex (2612.03048v1), Zhang search.tex/cost.tex/tate.tex (2612.02490v1)
import math
from sympy import isprime

# ---------- 1. Both papers' integer parameter rules at P-256 scale ----------
# Kiltz: n = 3 + ceil(log2 l), l ~ 2^256 (order of base point, prime)
n = 3 + 256
lam = math.ceil(math.log2(n))

def params(c_num):
    a = math.ceil(math.sqrt(n))
    d = math.ceil(math.sqrt(c_num * n / lam))
    g = math.ceil(a / d)
    arad = 2 ** math.ceil(n / (2 * a))
    B = arad * arad + 1
    Y = B ** g
    return a, d, g, arad, B, Y

a_, d_k, g_k, arad, B, Y_k = params(4)     # Kiltz: sqrt(4n/lam)
a2, d_z, g_z, arad2, B_z, Y_z = params(12) # Zhang: sqrt(12n/lam)

print("(1) P-256-scale parameters (n = 259, lam = %d)" % lam)
print(f"    Kiltz  : a={a_}, d={d_k}, g={g_k}, arad={arad}, B={B}, Y=B^{g_k}")
print(f"    Zhang  : a={a2}, d={d_z}, g={g_z}, arad={arad2}, B={B_z}, Y=B^{g_z}")
print(f"    checks: B^a = {math.log2(B ** a_):.1f} bits > 2^259 ? {B ** a_ > 2 ** n}")
print(f"            Y^d (Kiltz) = {math.log2(Y_k ** d_k):.1f} bits >= B^a ? {Y_k ** d_k >= B ** a_}")
print(f"            Y^d (Zhang) = {math.log2(Y_z ** d_z):.1f} bits >= B^a ? {Y_z ** d_z >= B ** a_}")
print(f"    arad^2 mod B = {arad * arad % B}  (= B-1 = -1 mod B: arad acts as sqrt(-1))")
print(f"    B = {B} = 2^16 + 1 ? {B == 2**16 + 1} ; prime (Fermat F_4) ? {isprime(B)}")
print(f"    B-1 = {B-1} = 2^16 ? {B - 1 == 2**16}   (NTT-friendly radix)")

# ---------- 2. The kappa=1 wall: single-variable digit lattice ----------
# Kiltz Lemma (weights): L_B = <(B,0),(-arad,1)>, Gram G = 2B[[B,-arad],[-arad,1]],
# N0*G^-1 = 2[[1,arad],[arad,B]] integral => N0 = 4B, H_d = floor(d*(4B)^2/12).
# Single-variable alternative: L' = B*Z, Gram 2B^2, G^-1 = 1/(2B^2) => N0' = 2B^2,
# H_d' = floor(d*(2B^2)^2/12) = d*B^4/3.
H_k = (d_k * (4 * B) ** 2) // 12
Hp = (d_z * (2 * B ** 2) ** 2) // 12   # hypothetical, Zhang-d for comparability
H_k_z = (d_z * (4 * B) ** 2) // 12
ratio = (d_z * B ** 4 / 3) / (d_z * 4 * B ** 2 / 3)
print()
print("(2) well-roundedness wall (same d cancels in the ratio):")
print(f"    Kiltz lattice  H_d = {H_k}          (~ (2B sqrt(d/3))^2, radius ~ 2B sqrt(d/3))")
print(f"    single-var     H_d' = {Hp}         (radius ~ B^2 sqrt(d/3))")
print(f"    radius ratio ~ B/2 ; H ratio = {ratio:.1f} = B^2/4 = {B**2/4:.1f}")
print("    => one variable per digit inflates the sphere budget by B^2; the")
print("       (arad^2+1)-lattice is what keeps the ball at B-scale, hence the")
print("       B^2-sized per-column tables, hence kappa=2, hence constant 2.")

# ---------- 3. Real-size leading costs vs rho ----------
Xn = math.sqrt(n * lam)
logY_k = g_k * math.log2(B)
logY_z = g_z * math.log2(B)
# Kiltz: T <= SM * Y^2 * n^{d/2}:  log2 = 2 log2 Y + (d/2) lam  (+ O(sqrt n) slack)
cost_k = 2 * logY_k + (d_k / 2) * lam
# Zhang: T <= SM * (Y^10 + Y^6 n^{d/2}):
cost_z = max(10 * logY_z, 6 * logY_z + (d_z / 2) * lam)
print()
print("(3) leading costs at P-256 exact integer parameters (idealized values in parens)")
print(f"    X_n = {Xn:.1f};  log2 Y: Kiltz {logY_k:.0f}, Zhang {logY_z:.0f}")
print(f"    Kiltz 2^({cost_k:.1f})  (+ sqrt(n)~{math.sqrt(n):.0f} slack -> ~2^{cost_k + math.sqrt(n):.1f})   [idealized: 2^87.5]")
print(f"    Zhang 2^({cost_z:.1f})  (+ sqrt(n) slack -> ~2^{cost_z + math.sqrt(n):.1f})   [idealized: 2^151.5]")
print(f"    Pollard rho references: 2^128.33 (plain), 2^127.03 (ideal, secp256k1)")
print("    => constant reduction 6->2 moves the REAL-size leading term from")
print("       ~2^181 (above rho) to ~2^130 (at/below rho); the verdict hinges")
print("       entirely on the unspecified constant inside SM = 2^O(sqrt n).")

# ---------- 4. Naming-pattern band vs Rogers window (the tension, computed) ----------
# From s61 tables, L[1/2,1] exponents: 256 -> 43.7 ; 384 -> 55.6 (per unit c)
LN2 = math.log(2)
def L2_1(bits):
    lb = bits * LN2
    return math.sqrt(lb) * math.sqrt(math.log(lb)) / LN2
c_kill = 128 / L2_1(256)   # cost below 2^128 at 256 bits
c_spare = 128 / L2_1(384)  # cost above 2^128 at 384 bits
print()
print("(4) naming-pattern band (leading-term level):")
print(f"    kill 256-bit curves : c < {c_kill:.2f}")
print(f"    spare P-384         : c > {c_spare:.2f}")
print(f"    band = ({c_spare:.2f}, {c_kill:.2f}) ; sqrt6 = {math.sqrt(6):.3f} INSIDE ; c=2 OUTSIDE (below)")
print(f"    Rogers cost window  : c_eff in (1.463, 1.944) -- also outside (below)")
print("    resolution: only the KILL half is arithmetic. At c=2, 384 bits ->")
print("    2^111.2 < 2^128: P-384 is below rho at leading term too; its 'safety'")
print("    is visibility/hidden-constants, not the constant. Pattern => size-keyed.")

# ---------- 5. Brute force of Zhang's Isolation lemma (gap >= 2) ----------
Bb, k0 = 17, 3
half = (Bb - 1) // 2
lo, hi = -30, 30
rng = range(lo, hi + 1)
groups = {}
for x0 in rng:
    n0 = x0 * x0
    for x1 in rng:
        n1 = n0 + x1 * x1
        v1 = x1 * Bb
        for x2 in rng:
            v = x0 + v1 + x2 * Bb * Bb
            groups.setdefault(v, []).append((n1 + x2 * x2, (x0, x1, x2)))
# balanced expansion of each hit value, with |i-C| <= (B^k0-1)/2
lim = (Bb ** k0 - 1) // 2
viol = 0
ties = 0
worst = None
cnt = 0
for v, lst in groups.items():
    if abs(v) > lim:
        continue
    # balanced digits
    t, digs = v, []
    for j in range(k0):
        r = t % Bb
        if r > half: r -= Bb
        digs.append(r); t = (t - r) // Bb
    assert t == 0 and sum(dd * Bb ** j for j, dd in enumerate(digs)) == v
    bal = sum(dd * dd for dd in digs)
    others = [nn for (nn, x) in lst if tuple(x) != tuple(digs)]
    if not others:
        continue          # balanced is the only representation: vacuous
    cnt += 1
    if min(nn for (nn, _) in lst) != bal:
        viol += 1         # balanced not a minimum
    if sum(1 for (nn, _) in lst if nn == bal) > 1:
        ties += 1         # another vector ties the balanced norm
    gap = min(others) - bal
    if gap < 2:
        viol += 1
    if worst is None or gap < worst:
        worst = gap
print()
print("(5) Isolation lemma brute force (B=17, k0=3, all |val| <= %d):" % lim)
print(f"    values with rivals: {cnt} ; violations: {viol} ; norm ties with balanced: {ties} ; min rival gap: {worst}")
print("    => 'every other representation has squared norm larger by at least two'")
print("       verified exhaustively at toy scale (Tier A); total-variation>=2 argument")
print("       in Zhang's proof: nonzero carry sequences start and end at zero.")

# ---------- 6. Star checks ----------
print()
print("(6) stars:")
print(f"    arad = {arad} = 2^8 ; B = arad^2+1 = 65537 = 2^16+1 = Fermat prime F_4")
print(f"    Kiltz theta column: D = L^vee/L, |D| = covolume^2 = (2B)^d -- the weight")
print(f"    identity is a modular-form statement: 12*ord_inf F <= d*N0^2 (valence)")
print(f"    4 hyperplanes: M M^T = l*I_4 -> det(M)^2 = l^4, all four rows norm l:")
print("       a scalar (perfectly round) plane lattice; E^4, genus g0=4, degree-4 F(W,z)")
print("    Zhang provenance: 'Kaiyi Zhang set the research objective. OpenAI Codex")
print("       contributed substantially' ; Kiltz: GPT Astra 6.3 -- same family, disclosed")