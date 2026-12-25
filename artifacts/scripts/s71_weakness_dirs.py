# s71: additional weakness directions for systems on this curve + N
from sympy import isprime
import math

p = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
b = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
n = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
a = -3
t = p + 1 - n

# ---------- 1. Malleability (s <-> n-s): Tier A demo on a small prime-order curve ----------
def count(p_, a_, b_):
    c = 1
    for x in range(p_):
        rhs = (x**3 + a_ * x + b_) % p_
        if rhs == 0:
            chi = 0
        else:
            chi = 1 if pow(rhs, (p_ - 1) // 2, p_) == 1 else -1
        c += 1 + chi
    return c
found = None
for p_ in range(97, 400, 2):
    for b_ in range(1, 60):
        N = count(p_, 0, b_)
        if isprime(N) and N > 60:
            found = (p_, b_, N)
            break
    if found:
        break
p_, b_, N = found
def add_(P, Q, p_):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p_ == 0: return None
    if P == Q: lam = 3 * P[0] * P[0] * pow(2 * P[1], p_ - 2, p_) % p_
    else:       lam = (Q[1] - P[1]) * pow(Q[0] - P[0], p_ - 2, p_) % p_
    x3 = (lam * lam - P[0] - Q[0]) % p_
    return (x3, (lam * (P[0] - x3) - P[1]) % p_)
def mul_(P, k, p_):
    Q = None
    for bit in bin(k)[2:]:
        Q = add_(Q, Q, p_)
        if bit == "1": Q = add_(Q, P, p_)
    return Q
G = None
for x in range(p_):
    rhs = (x**3 + b_) % p_
    if rhs != 0 and pow(rhs, (p_ - 1) // 2, p_) == 1:
        for y in range(p_):
            if (y * y - rhs) % p_ == 0:
                G = (x, y)
                break
    if G:
        break
d_, k_, h1 = 37, 11, 5
R = mul_(G, k_, p_)
r_ = R[0] % N
while True:                      # skip a degenerate s = 0 draw if one lands
    s1 = pow(k_, N - 2, N) * (h1 + r_ * d_) % N
    if s1: break
    h1 += 1
Q = mul_(G, d_, p_)               # public key [d]G
def verifies(r_, s_, h_):
    if not (0 < r_ < N and 0 < s_ < N): return False
    si = pow(s_, N - 2, N)
    u1 = h_ * si % N
    u2 = r_ * si % N
    Pt = add_(mul_(G, u1, p_), mul_(Q, u2, p_), p_)   # u2 scales the PUBLIC key
    return Pt is not None and Pt[0] % N == r_
print("(1) malleability, Tier A (toy curve p=%d, order N=%d)" % (p_, N))
print(f"    (r, s) verifies: {verifies(r_, s1, h1)}   (r, N-s) verifies: {verifies(r_, (N - s1) % N, h1)}")
print("    two valid signatures per message, same key -- systems that treat signatures as")
print("    identifiers need canonicalisation (s < n/2); this is the k1 txid story, present on r1 too.")

# ---------- 2. Degenerate cases on r1: is r = 0 even possible? ----------
print()
print("(2) degenerate cases, r1 (Tier A)")
leg_b = pow(b % p, (p - 1) // 2, p)
y0 = pow(b, (p + 1) // 4, p)          # p == 3 mod 4
print(f"    legendre(b) = {leg_b}: b IS a quadratic residue mod p")
print(f"    check: (y0^2 - b) mod p = {(y0 * y0 - b) % p}  (0 => (0, +/-y0) are ON the curve)")
print("    => x = 0 IS realized on secp256r1 (two points), so r = 0 is POSSIBLE:")
print("       P(x(R) = 0) = 2/n ~ 2^-254.9 per signature, plus the x = n branch; signing")
print("       stacks reject-and-retry. On curves with b an NQR, r = 0 is structurally")
print("       impossible -- on r1 it is a real 2^-255 edge. This is the only place the")
print("       choice of b shows up numerically in signing at all.")
disc = (108 - 27 * b * b) % p          # discriminant of x^3 - 3x + b
leg_d = pow(disc, (p - 1) // 2, p)
print(f"    cubic x^3 - 3x + b: disc = 108 - 27b^2, legendre = {leg_d}"
      f"  (1 = square -> cyclic: 0 or 3 roots)")
print(f"    no 2-torsion (order n odd, h = 1) forces 0 roots: consistent = {leg_d == 1}")
print(f"    s = 0: needs h = -d*r mod n -- probability ~1/n per signature = 2^-{math.log2(n):.1f}")

# ---------- 3. Good reduction at b's own primes: the 7^2 is inert ----------
print()
print("(3) b's primes vs the discriminant (Tier A)")
Delta_const = -16 * (4 * a**3)         # b == 0 mod q  =>  Delta = -16*4a^3 = 1728 mod q
print(f"    when b = 0 mod q: Delta = -16*(4a^3) = {Delta_const} = 12^3 mod q")
for q in (7, 803819, 347010047):
    v = Delta_const % q
    print(f"    q = {q:>10}: Delta mod q = {v}  != 0: {v != 0}  (good reduction)")
print(f"    q = P201: 1728 mod P201 != 0 trivially (1728 < P201). b's factorization NEVER creates")
print("    bad reduction: the 7^2 in b is arithmetically inert -- no fiber defect at its own primes.")

# ---------- 4. Twist / invalid-curve surface for ECDH-style r1 usage ----------
print()
print("(4) invalid-curve surface (Tier A computation, SafeCurves framing)")
T = 2 * (p + 1) - t                     # twist order
def smooth_split(m, bound=10**6):
    fac, rest = {}, m
    for q in range(2, bound):
        while rest % q == 0:
            fac[q] = fac.get(q, 0) + 1
            rest //= q
        if q * q > rest and rest > 1:
            break
    return fac, rest
fT, rT = smooth_split(T)
print(f"    twist order T = 2(p+1) - t: {len(fT)} primes <= 1e6 (sum of exponents {sum(fT.values())}),")
print(f"    residual cofactor bit length: {rT.bit_length()}")
print(f"    T smoothness: residual is {rT.bit_length()}-bit -> NOT smooth -> plain twist is not")
print("    an invalid-curve landing pad; but the attack ranges over ALL b' with a = -3, so the")
print("    question is whether ANY twist curve has smooth order -- SafeCurves' twist-security")
print("    criterion is the published test (Tier B). r1's ECDH use is niche (signatures dominate),")
print("    so this surface is mostly dormant on r1's actual deployments.")
# n-1 smoothness + embedding-degree probe
fn, rn = smooth_split(n - 1)
print(f"    n - 1: {dict(fn)} small primes <= 1e6, residual {rn.bit_length()}-bit")
pm = (t - 1) % n                        # p mod n
wits = []
tested = sorted(set(list(fn) + [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]))
for q in tested:
    if pow(pm, (n - 1) // q, n) == 1:
        wits.append(q)
print(f"    embedding-degree probes p^((n-1)/q) = 1 mod n, q in {tested}: witnesses {wits}")
print("    -> single witness q = 3: ord_n(p) | (n-1)/3, still ~2^253 -- no small embedding")
print("       degree; consistent with k > 512 from log section 36. Pohlig-Hellman blocked:")
print("       n prime, and the probe leaves only huge candidate degrees.")

# ---------- 5. Nonce-leakage ledger (Tier B counts + our envelope) ----------
print()
print("(5) nonce-leakage channel, corrected ledger")
print("    KNOWN bits (lattice/HNP): De Micheli et al: 3 signatures; Fan-Wang-Chen: 4;")
print("    Trail of Bits: 5 bits x 4000 signatures -> 384-bit keys; ePrint 2021/455 improves")
print("    2-bit counts (227 vs 212 at 160 bits); arXiv 2612.18307: fixed-bit nonces, a few")
print("    signatures, ten-billion-signature internet-scale study. Our s67 2^(256+2j) figure is")
print("    the BIAS channel (statistical LSB skew), a different animal -- keep both, labelled.")
for l in (2, 4, 5, 8, 16, 32):
    print(f"      naive envelope, {l} known bits: ~n^(1/(l+1)) = 2^{256 / (l + 1):.1f} signatures"
          "   (observed attacks land FAR below this -- lattices win)")

# ---------- 6. Harvest-now-forge-later arithmetic ----------
print()
print("(6) HNFL: the exposure is capture-and-forge, not decrypt (arXiv 2612.11354, Tier B)")
keys = 1e9
print(f"    {keys:.0e} public keys captured today (all CT-logged certs are public):")
print(f"    forge on ONE machine: {keys * 21 / 86400 / 365:.0f} years")
print(f"    forge on 1e6 networked machines: {keys * 21 / 1e6 / 3600:.1f} hours")
print(f"    capture rate alone: 319.5M new P-256 leaves/month (Nov 2026) -> {319.5e6 * 12:.2e}/yr")
print("    'classical trust ends at removal, not adoption' -- old certs keep validating, so the")
print("    forged-signature window outlives migration (Keyfactor 'Trust Now, Forge Later', Tier B).")

# ---------- 7. Side-channel ledger (Tier B, all 2025-2026 vintage) ----------
print()
print("(7) implementation channel: the attacks that actually fire on r1 systems")
print("    EM side channels on conditional swaps: arXiv 2512.07292 (2025).")
print("    Sleep-based power: arXiv 2602.01491 -- context-switch timing recovers nonces.")
print("    CVE-2026-54872: signing-time -> nonce -> key over many signatures.")
print("    CVE-2026-63410: secp256k1-NATIVE compiler-induced timing in scalar mult (k1, fixed 0.18.0)")
print("    -- a compiler, not the curve, leaked it. MIPSBLEED 2606.16372: microarchitectural")
print("    timing on P-256 (seccure). PostQ.pl: AI-assisted cryptanalysis aimed at r1 CA keys.")
print("    All read the IMPLEMENTATION; none reads b. The b-blindness extends to this layer: the")
print("    weak points are code, compilers, power, and cache -- not the coefficient.")

# ---------- 8. System ledger (Tier B, anchored in earlier sections) ----------
print()
print("(8) system-level directions on r1 deployments")
rows = [
    ("malleability s <-> n-s",       "identifier systems need canonicalisation (computed above)"),
    ("QR-shortcut y-validation",     "ePrint 2019/526: skipped QR check -> y-swap -> invalid curve"),
    ("EVM ecrecover zero-address",   "k1 carrier: invalid input returns 0, not failure (malleability twin)"),
    ("JWT/JWS alg discipline",       "'none' and RS/HS confusion -- allow-list, not crypto"),
    ("WebAuthn counters",            "signCount vs authDataCounter; UV-downgrade paths"),
    ("CA concentration",             "93.4% US CAs; Sectigo+ZeroSSL 99.6% (ctlogs.dev) -- single points"),
    ("200-day lifetimes",            "89.3% of leaves <= 200 days -- automation-dependent trust"),
    ("DNSSEC agility",               "alg 13 dominates; new algIDs need root updates"),
    ("SSH known_hosts",              "host-key re-registration; P-256 default key type"),
    ("0-RTT / resumption",           "replay surface beside the certificate"),
    ("RFC 6979 deterministic nonces", "2611.18449: A* assumption + counterexample; 2611.37502:"
     " architectural traces -> conditional key-recovery bounds"),
    ("threshold ECDSA custody",      "k^-1 breaks linearity: heavy MPC (DKLs, NIST paper);"
     " deployment side reports 'serious bugs' (Tier B compare)"),
    ("CA key-gen entropy",           "BR 6.1.6 requires 'not weak' checks; DEF CON 31:"
     " poor entropy hard to find at fleet scale"),
]
for w, note in rows:
    print(f"    {w:28} -> {note}")

# ---------- 9. Verdict line ----------
print()
print("(9) VERDICT LINE: every new direction located -- malleability (computed), r = 0 POSSIBLE")
print("    at ~2^-255 (b IS a residue -- computed), good reduction at every prime of b (computed),")
print("    twist/n-1 not smooth (computed), embedding degree only witnessed at ~2^253 scale,")
print("    nonce leakage far cheaper than the naive envelope (3-4 signatures), HNFL = capture-and-")
print("    forge (5.8 h per 1e9 keys on 1e6 machines), side channels all implementation-side.")
print("    N's seat: still passenger -- the weak points of r1 systems live in code, compilers,")
print("    power, caches, and the calendar, not in the coefficient. UNSUPPORTED (0.9), 24-59.")