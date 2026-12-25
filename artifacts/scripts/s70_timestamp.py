# s70: the NIST-prime timestamp -- numerical-system probe and cross-field connections
import math
from datetime import datetime, timezone
from sympy import isprime, factorint

def unix(when):
    return int(datetime.fromisoformat(when).replace(tzinfo=timezone.utc).timestamp())

t = unix("1997-08-16 01:52:34")          # P-256's run start
print("(1) the timestamp as a number")
print(f"    t = {t}")
print(f"    hex(t) = {t:x}   bit_length = {t.bit_length()}   ~ 2^{math.log2(t):.1f}")
ds = sum(int(d) for d in str(t))
print(f"    digit sum = {ds}, digital root = {1 + (ds - 1) % 9}")
f = factorint(t)
print(f"    factorization: {dict(f)}")
for q, e in f.items():
    print(f"      {q}^{e}: prime {isprime(q)}")

print()
print("(2) the LCG constants, Hull-Dobell check (number theory, Tier A)")
A, C, M = 0x5DEECE66D, 0xB, 2**48
print(f"    multiplier a = 0x5DEECE66D = {A}, increment c = {C}, modulus 2^48 = {M}")
print(f"    c odd: {C % 2 == 1}   a mod 4 = {A % 4}  (a == 1 mod 4: {A % 4 == 1})")
print(f"    => Hull-Dobell: FULL period {M} = {M} states (c odd and a == 1 mod 4)")
g = math.gcd(A - 1, M)
print(f"    fixed points: x(a-1) = -c mod 2^48; gcd(a-1, 2^48) = {g}; g | c: {C % g == 0}"
      f"  -> {('has' if C % g == 0 else 'NO')} fixed points, {g if C % g == 0 else 0} solutions")
print(f"    c = 11 prime: {isprime(11)}")

print()
print("(3) 2^48 +/- 1 -- cyclotomic factorizations and the session resonance")
lhs = 2**48 + 1
r1, r2 = 2**16 + 1, 2**32 - 2**16 + 1
print(f"    2^48 + 1 = (2^16 + 1)(2^32 - 2^16 + 1) = {r1} x {r2}: exact: {r1 * r2 == lhs}")
print(f"    factor(2^32 - 2^16 + 1) = {dict(factorint(r2))}")
print(f"    factor(2^48 - 1) = {dict(factorint(2**48 - 1))}   [= (2^24-1)(2^24+1)]")
print(f"    factor(2^24 + 1) = {dict(factorint(2**24 + 1))}")
print(f"    RESONANCE (Tier D reading, Tier A arithmetic): the session's digit-lattice base")
print(f"    B = 65537 = 2^16 + 1 (s63/s64: the isolation-lemma radix, Fermat prime) DIVIDES")
print(f"    2^48 + 1, the LCG-adjacent cyclotomic number: 65537 | 2^48+1 = {lhs // 65537} x 65537.")
print(f"    And 65537 | 2^48 + 1 while 2^16 == -1 mod 65537 -- the same relation the whole")
print(f"    digit-lattice story runs on (B = A^2 + 1, A^2 = -1 mod B).")

print()
print("(4) the seeded state's residue mod B (2^16 = -1 mod 65537 at work)")
B = 65537
state = (t << 16) | 0x330E
direct = state % B
via = (0x330E - t) % B          # t*2^16 = -t mod B
print(f"    state = (t << 16) | 0x330E = {state}")
print(f"    state mod 65537: direct = {direct}; via (13070 - t) mod 65537 = {via}; match: {direct == via}")
print("    the timestamp enters the digit lattice's own modulus through 2^16 = -1 (Tier A arithmetic).")

print()
print("(5) the binary runs' real clock -- 'February 1984' check (Tier A)")
tb = unix("1998-04-17 15:24:18")
real = datetime.fromtimestamp(tb // 2, tz=timezone.utc)
print(f"    published run stamp {tb}; srand48(t/2) with t/2 = {tb // 2} -> {real.isoformat()}")
print(f"    reads as February 1984: {real.year == 1984 and real.month == 2}  (article's claim)")

print()
print("(6) the run table -- gaps, counts, factorizations")
runs = [("P-192", "1997-05-18 14:45:34", 139), ("prime239v1-3", "1997-05-15 15:49:03", 2185),
        ("P-521", "1997-08-08 01:12:04", 1136), ("P-256", "1997-08-16 01:52:34", 1842),
        ("P-384", "1997-08-30 14:50:08", 2688), ("P-224", "1998-04-03 12:52:07", 7026)]
prev = None
for name, when, cand in sorted(runs, key=lambda r: unix(r[1])):
    ts = unix(when)
    gap = "" if prev is None else f"  gap = {(ts - prev) / 86400:.2f} days"
    print(f"    {name:14} {when}  candidates #{cand}{gap}")
    prev = ts
print(f"    1842 = {1842} = {dict(factorint(1842))}; total draws 1842*20 = {1842 * 20} = {dict(factorint(1842 * 20))}")
print(f"    shared factor between candidate count and total draws: 307 (prime: {isprime(307)})")
print(f"    0x330E = {0x330E} = {dict(factorint(0x330E))};  1307 prime: {isprime(1307)}")
print(f"    1307 = 1000 + 307 -- the '...07' rhyme with the 307 above (Tier D)")

print()
print("(7) date-field numerology (Tier D, never load-bearing)")
comps = {"1997": 1997, "08": 8, "16": 16, "01": 1, "52": 52, "34": 34}
fib = {1, 2, 3, 5, 8, 13, 21, 34, 55}
print(f"    1997 prime: {isprime(1997)};  16 = 2^4")
print(f"    Fibonacci membership: " + ", ".join(f"{v}:{'Fib' if v in fib else '-'}" for v in comps.values()))
print(f"    1, 8, 34 are Fibonacci; 1997, 16, 52 are not. Digital root of the full stamp digits:",
      1 + (sum(int(d) for d in "19970816015234") - 1) % 9)

print()
print("(8) crossings mod t (Tier D)")
N = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
p = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
n = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
seed = int(EXTRACT) if False else int("C49D360886E704936A6678E1139D26B7819F7E90", 16)
for nm, val in (("N (b)", N), ("p", p), ("n", n), ("seed", seed)):
    print(f"    {nm:8} mod t = {val % t}")
print("    (no structure expected; recorded for the ledger)")

print()
print("(9) N's own factorization, re-verified (Tier A, matches log section 2)")
small = 7 * 7 * 803819 * 347010047
big = N // small
print(f"    N / (7^2 * 803819 * 347010047) = {big}")
print(f"    exact division: {N % small == 0};  cofactor prime (BPSW): {isprime(big)}")
print(f"    cofactor bit length: {big.bit_length()}")

print()
print("(10) the symbol collision (Tier D, recorded)")
print(f"    Frobenius trace |t_trace| ~ 2^126.1 vs Unix timestamp t ~ 2^{math.log2(t):.1f}: same letter,")
print("    different fields -- the trace lives in Hasse's bound, the timestamp in srand48's seed.")

print()
print("(11) VERDICT LINE: Tier A items -- Hull-Dobell full period, NO fixed points, 65537 | 2^48+1,")
print("    the 2^16 = -1 residue identity, February-1984 recovery. Tier D items -- Fibonacci fields,")
print("    the 307/1307 rhyme, crossings mod t, digital roots: none load-bearing. The timestamp is a")
print("    clock reading; its number theory is ordinary and its mysticism is optional. Verdict")
print("    UNSUPPORTED (0.9) holds, section 24 through 58.")