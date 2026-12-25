# s58: external-database cross-check -- DiSSECT P-256 record vs session constants (Tier A re-derivations)
p = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
n = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
gx = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296

# DiSSECT-recorded values (external database)
diss_order = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
diss_trace = 0x4319055358E8617B0C46353D039CDAF
diss_j     = 0x1198954424EBB0F8479DE43131CAECE8EE0A9B13A558C21E0B2F74E3FCD36AA3
diss_cm    = 0x3EE69E4C05512A2FEB42C40318A014AE4C618EC481B963D8454F2455EA5E97C5B
diss_seed  = 0xC49D360886E704936A6678E1139D26B7819F7E90

print("(1) order == DiSSECT order:", n == diss_order)
t = p + 1 - n
print("(1) t = p+1-n == DiSSECT trace:", t == diss_trace, "; non-anomalous (t != 1):", t != 1)
prod = 0x71 * 0x9D9 * 0x31A9 * 0x34A4DF * 0x182F43483A7C4142681
print("(1) DiSSECT trace factorization product == t:", prod == t, f"({prod.bit_length()} bits vs {t.bit_length()})")

# (2) j-invariant mod p from the s57 identity: j = -2^8*3^3/((N-2)(N+2)) = -6912/(N^2-4)
inv = pow((N * N - 4) % p, p - 2, p)
jmod = (-6912 * inv) % p
print("(2) j mod p == DiSSECT j-invariant:", jmod == diss_j)
print("(2) j hex:", hex(jmod)[:20], "...")

# (3) CM discriminant: m = 4p - t^2, strip square factors by trial division to 10^6
m = 4 * p - t * t
s2 = 1
x = m
d = 2
while d <= 10**6 and d * d <= x:
    while x % (d * d) == 0:
        x //= d * d
        s2 *= d * d
    d += 1
print("(3) m = 4p - t^2 bits:", m.bit_length(), "; stripped square part bits:", s2.bit_length(), "; residual bits:", x.bit_length())
print("(3) residual == DiSSECT |cm_disc|:", x == diss_cm, f"(ratio {diss_cm / x if x else None})")
print("(3) |D| >= 2^252 check -- DiSSECT bits:", diss_cm.bit_length(), "; residual bits:", x.bit_length())

# (4) seed hex provenance vs session record (c49d3608...819f7e90)
print("(4) DiSSECT seed hex:", hex(diss_seed))
print("(4) seed prefix/suffix matches cipherbase fragment:", hex(diss_seed).startswith("0xc49d3608") and hex(diss_seed).endswith("819f7e90"))

# (5) generator x-coordinate hamming weight (DiSSECT weight-1 statistics context)
print("(5) popcount(Gx) =", bin(gx).count("1"))