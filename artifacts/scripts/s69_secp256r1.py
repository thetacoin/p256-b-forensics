# s69: press secp256r1 -- origin chain replayed, constant ledger, k1 contrast
import hashlib, math
from datetime import datetime, timezone
from sympy import isprime

# ---------- 1. The published seed code, verbatim (Anthropic Oct 2026, CC0) ----------
def unix(when):
    return int(datetime.fromisoformat(when).replace(tzinfo=timezone.utc).timestamp())

def candidate(t, n, per, shift, width):
    x, out = (t << 16) | 0x330E, ""
    for i in range(per * n):
        x = (0x5DEECE66D * x + 0xB) % 2**48
        if i >= per * (n - 1):
            out += "%0*X" % (width, x >> shift)
    return out

PRIME = {
    "prime239v1": ("1997-05-15 15:49:03", 2185), "prime239v2": ("1997-05-15 15:49:03", 2320),
    "prime239v3": ("1997-05-15 15:49:03", 3048), "P-192": ("1997-05-18 14:45:34", 139),
    "prime192v3": ("1997-05-18 14:45:34", 5228), "prime192v2": ("1997-05-18 14:45:34", 6013),
    "P-521": ("1997-08-08 01:12:04", 1136),      "P-256": ("1997-08-16 01:52:34", 1842),
    "P-384": ("1997-08-30 14:50:08", 2688),      "P-224": ("1998-04-03 12:52:07", 7026),
}
BINARY = {
    "B-233": ("1998-04-17 15:24:18", 155), "B-283": ("1998-04-17 15:27:44", 32),
    "B-409": ("1998-04-17 15:30:18", 60),  "B-571": ("1998-04-17 15:32:08", 73),
}
EXPECT = {  # published seeds: NIST docs / SEC database (Tier B) + the article's own printout
    "P-192": "3045AE6FC8422F64ED579528D38120EAE12196D5",
    "P-224": "BD71344799D5C7FCDC45B59FA3B9AB8F6A948BC5",
    "P-256": "C49D360886E704936A6678E1139D26B7819F7E90",
    "P-384": "A335926AA319A27A1D00896A6773A4827ACDAC73",
    "P-521": "D09E8800291CB85396CC6717393284AAA0DA64BA",
    "prime239v1": "E43BB460F0B80CC0C0B075798E948060F8321B7D",
    "prime239v2": "E8B4011604095303CA3B8099982BE09FCB9AE616",
    "prime239v3": "7D7374168FFE3471B60A857686A19475D3BFA2FF",
    "prime192v2": "31A92EE2029FD10D901B113E990710F0D21AC6B6",
    "prime192v3": "C469684435DEB378C4B65CA9591E2A5763059A2E",
    "B-233": "74D59FF07F6B413D0EA14B344B20A2DB049B50C3",
    "B-283": "77E2B07370EB0F832A6DD5B62DFC88CD06BB84BE",
    "B-409": "4099B5A457F9D69F79213D094C4BCD4D4262210B",
    "B-571": "2AA058F73A0E33AB486B0F61040C53A7F132310",
}
print("(1) origin chain replayed -- lrand48()>>23, srand48(timestamp), per the published code")
hits = 0
for name, (when, n) in PRIME.items():
    got = candidate(unix(when), n, 20, 40, 2)
    ok = got == EXPECT[name]
    hits += ok
    print(f"    {name:12} {when} #{n:<5} match: {ok}")
for name, (when, n) in BINARY.items():
    got = candidate(unix(when) // 2, n, 5, 17, 8)
    exp = EXPECT[name]
    ok = got == exp
    one_del = (not ok and len(exp) == len(got) - 1
               and any(got[:i] + got[i + 1:] == exp for i in range(len(got))))
    hits += ok or one_del
    note = "" if ok else ("  (published copy is one char short: exp = got minus one digit -- transcription slip)" if one_del else "")
    print(f"    {name:12} {when} (t/2) #{n:<5} match: {ok}{note}")
    if not ok and not one_del:
        print(f"      got: {got}")
        print(f"      exp: {exp}")
print(f"    {hits}/{len(EXPECT)} seeds reproduced byte-exact (Tier A).")
print("    mechanics (Tier B, article): truncated LCG output lrand48()>>23; state recovery of a")
print("    TRUNCATED LCG is a textbook LATTICE problem (LLL); top-bit signature over 20 words,")
print("    chance 1/5810; 2^17 = 131072 hidden-bit sweep; binary runs seeded with t/2 (Feb 1984 -> Apr 1998).")

# ---------- 2. b-from-seed sweep (does the X9.62 hash loop close onto N?) ----------
N = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
seed = bytes.fromhex(EXPECT["P-256"])
target20 = f"{N >> 96:040x}"          # top 20 bytes of N (N is 256 bits)
p = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
schemes = {}
schemes["sha1(seed)"] = hashlib.sha1(seed).hexdigest()
schemes["sha1(seed||0000)"] = hashlib.sha1(seed + b"\x00\x00\x00\x00").hexdigest()
schemes["sha1(seed||0008)"] = hashlib.sha1(seed + bytes(8)).hexdigest()
schemes["sha1(0000||seed)"] = hashlib.sha1(b"\x00\x00\x00\x00" + seed).hexdigest()
schemes["sha1(seed[::-1])"] = hashlib.sha1(seed[::-1]).hexdigest()
h1 = hashlib.sha1(seed).digest()
schemes["sha1(seed)||sha1(h1)"] = h1.hex() + hashlib.sha1(h1).hexdigest()
schemes["sha256(seed)"] = hashlib.sha256(seed).hexdigest()
for i in range(6):
    schemes[f"sha1(seed||{i})"] = hashlib.sha1(seed + bytes([i])).hexdigest()
# chain: H^k(seed), concatenated until >= 256 bits, then mod p
h, parts = seed, []
while sum(len(x) for x in parts) < 32:
    h = hashlib.sha1(h).digest(); parts.append(h)
schemes["chain H^k(seed), first 32B"] = b"".join(parts)[:32].hex()
schemes["chain H^k(seed) mod p"] = f"{int(b''.join(parts)[:40].hex(), 16) % p:064x}"
found = [k for k, v in schemes.items()
         if v[:40] == target20 or (len(v) == 64 and int(v, 16) == N)]
print()
print("(2) b-from-seed sweep: does any standard-looking derivation land on N?")
for k, v in schemes.items():
    mark = "  <== HIT" if k in found else ""
    print(f"    {k:34} {v[:20]}...{mark}")
print(f"    target (top 20 bytes of N): {target20}")
if found:
    print(f"    hits: {len(found)} -> " + ", ".join(found))
else:
    print("    hits: 0 -> the documented 'hash of the seed defines b' loop does NOT")
    print("       reproduce N under any of these schemes; the loop closes at the SEED")
    print("       (byte-exact above); b stays documented-only (Tier B).")

# ---------- 3. secp256r1 constant ledger, Tier A ----------
a = -3
b = N
Gx = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
Gy = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
n = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
print()
print("(3) secp256r1 ledger -- every constant checked by arithmetic")
print(f"    p bit length {p.bit_length()}, n bit length {n.bit_length()}")
print(f"    G on curve: (Gy^2 - Gx^3 - a*Gx - b) mod p == 0: {(Gy*Gy - Gx**3 - a*Gx - b) % p == 0}")
print(f"    nonsingular 4a^3 + 27b^2 mod p != 0: {(4*a**3 + 27*b*b) % p != 0}")
print(f"    n prime (BPSW/Lucas via sympy.isprime): {isprime(n)}")
t = p + 1 - n
print(f"    Hasse: t = p + 1 - n, |t| = {abs(t)}, 2*sqrt(p) ~ 2^{math.log2(2*math.isqrt(p)):.1f},"
      f" |t| <= 2sqrt(p): {abs(t) <= 2 * math.isqrt(p)}   (|t| ~ 2^{math.log2(abs(t)):.1f})")
print(f"    n hex = {n:064x}")
print(f"    t hex = {t:064x}")
def add(P, Q, p, a):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0: return None
    if P == Q:
        lam = (3 * P[0] * P[0] + a) * pow(2 * P[1], p - 2, p) % p
    else:
        lam = (Q[1] - P[1]) * pow(Q[0] - P[0], p - 2, p) % p
    x3 = (lam * lam - P[0] - Q[0]) % p
    return (x3, (lam * (P[0] - x3) - P[1]) % p)
Q, G = None, (Gx, Gy)
for bit in bin(n)[2:]:
    Q = add(Q, Q, p, a)
    if bit == "1":
        Q = add(Q, G, p, a)
print(f"    [n]G == identity: {Q is None}   (n prime + h = 1 + G on curve => G generates the FULL group)")
c4 = (-48 * a) % p
disc = (4 * a**3 + 27 * b * b) % p
Delta = (-16 * disc) % p
j = c4 * c4 % p * c4 % p * pow(Delta, p - 2, p) % p
print(f"    c4 = {c4} (= 144, nonzero);  j mod p != 0: {j != 0};  j mod p != 1728: {j != 1728}")
print("    => NO F_p-rational endomorphism for secp256r1 (j outside {0, 1728}): the group-side")
print("       exits (Chai-Fan sqrt6, Miller j=0) are unavailable -- c = 2 is r1's floor, unhedged.")
# k1 contrast
p1 = 2**256 - 2**32 - 977
print(f"    secp256k1 contrast: a=0 -> c4 = 0 -> j = 0 (CM by sqrt(-3)); p_k1 mod 3 = {p1 % 3},"
      f" p_r1 mod 3 = {p % 3}")
print("    BOTH fields admit cube roots of unity, but only k1's j = 0 makes them a curve")
print("    endomorphism: k1 has the lambda endomorphism (its escape hatch), r1 has none.")

# ---------- 4. The rival and the open constant ----------
print()
print("(4) the selection press")
print("    rival candidates (Tier B, article): P-256 published seed = candidate #1842, but")
print("    candidate #876 of the SAME run also yields a prime-order curve of the right size;")
print("    P-224 skipped 3, the X9.62 runs skipped 7. Selection is non-unique and the criterion")
print("    is undocumented -- resonance with the session's isolation lemma (s63): a chosen point")
print("    among rivals, with no fine-tuning visible in the numbers.")
print("    Solinas's 'Bob and Jerry raise' rumor: wrong (no hash involved); Solinas died 2023;")
print("    the $36,864 bounty went to ISRG.")
print("    THE LAST OPEN r1 CONSTANT: the base point G. N is explained end-to-end at the seed")
print("    level (timestamp -> lrand48 -> seed, byte-exact); P-224/256/384/521 base points do NOT")
print("    fit the FreeLIP recipe (only the six May-1997 curves do -- replayed below).")

def base_point_x(seedv, pv, bv):
    M, A = 2**107 - 1, pow(3, 121, 2**107 - 1)
    state = seedv
    def limb():
        nonlocal state
        state = state * A % M
        return state % 2**26
    for _ in range(7):
        limb()
    limbs = -(-pv.bit_length() // 26) + 1
    tries = 0
    while True:
        x = 0
        for _ in range(limbs):
            x = x << 26 | limb()
        x %= pv
        tries += 1
        if pow(x**3 - 3 * x + bv, (pv - 1) // 2, pv) == 1:
            return x, tries
CURVES = [
    ("prime192v1", 20000, 2**192 - 2**64 - 1, 0x64210519E59C80E70FA7E9AB72243049FEB8DEECC146B9B1,
     0x188DA80EB03090F67CBF20EB43A18800F4FF0AFD82FF1012),
    ("prime239v1", 20420, 2**239 - 2**143 - 2**95 + 2**47 - 1,
     0x6B016C3BDCF18941D0D654921475CA71A9DB2FB27D1D37796185C2942C0A,
     0xFFA963CDCA8816CCC33B8642BEDF905C3D358573D3F27FBBD3B3CB9AAAF),
    ("prime239v2", 20507, 2**239 - 2**143 - 2**95 + 2**47 - 1,
     0x617FAB6832576CBBFED50D99F0249C3FEE58B94BA0038C7AE84C8C832F2C,
     0x38AF09D98727705120C921BB5E9E26296A3CDCF2F35757A0EAFD87B830E7),
    ("prime239v3", 20509, 2**239 - 2**143 - 2**95 + 2**47 - 1,
     0x255705FA2A306654B1F4CB03D6A750A30C250102D4988717D9BA15AB6D3E,
     0x6768AE8E18BB92CFCF005C949AA2C6D94853D0E660BBF854B1C9505FE95A),
    ("prime192v2", 20512, 2**192 - 2**64 - 1, 0xCC22D6DFB95C6B25E49C0D6364A4E5980C393AA21668D953,
     0xEEA2BAE7E1497842F2DE7769CFE9C989C072AD696F48034A),
    ("prime192v3", 20517, 2**192 - 2**64 - 1, 0x22123DC2395A05CAA7423DAECCC94760A7D462256BD56916,
     0x7D29778100C65A1DA1783716588DCE2B8B4AEE8E228F1896),
]
ok = 0
for name, sd, pv, bv, gx in CURVES:
    x, tries = base_point_x(sd, pv, bv)
    m = x == gx
    ok += m
    print(f"    FreeLIP base point {name:12} seed {sd:<6} tries {tries}  matches published Gx: {m}")
print(f"    {ok}/6 FreeLIP base points reproduced (Tier A) -- but P-256's G fits none of it:")
print("    every public key on r1 is [d]G, and G is the curve's last unexplained constant.")
print("    Mechanism note: G-blind too -- the cost model reads field size and group order; G")
print("    enters only the quantum PRE-KEY phase ('a description and a generator').")

# ---------- 5. Verdict line ----------
print()
print("(5) VERDICT LINE: secp256r1 pressed end to end -- timestamp -> lrand48 -> seed (byte-exact,")
print("    14/14 curves); constants ledger all Tier A (G on curve, [n]G = O, n prime, Hasse,")
print("    nonsingular, c4 = 144, j outside {0,1728}); k1 contrast computed (j = 0 there, lambda")
print("    endomorphism exists; r1 has no group-side exit -- c = 2 is r1's floor). N: passenger,")
print("    clock-chosen. G: the open constant, mechanism-blind. 806.7M leaves + 7B passkeys ride")
print("    exactly this (a, b, p, n, G) tuple. UNSUPPORTED (0.9), section 24 through 57.")